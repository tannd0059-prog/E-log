"""
End-to-end API & Engine verification suite for GS1 AI Logistics Navigator.
"""

from __future__ import annotations

import os
import sys

import pytest
from fastapi.testclient import TestClient

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)


@pytest.fixture()
def client(tmp_path, monkeypatch):
    db_file = str(tmp_path / "test_gs1.db")
    monkeypatch.setenv("DATABASE_PATH", db_file)

    import database
    database.DEFAULT_DB_PATH = db_file
    monkeypatch.setattr(database, "DEFAULT_DB_PATH", db_file)

    import main
    # Ensure database module functions use tmp db_file by default if passed explicitly,
    # and patch default parameter bindings in main via init_db/save_session
    orig_get_conn = database.get_conn

    def patched_get_conn(path=db_file):
        return orig_get_conn(db_file)

    monkeypatch.setattr(database, "get_conn", patched_get_conn)

    with TestClient(main.app) as tc:
        yield tc


def test_health_and_static_pages(client: TestClient):
    res = client.get("/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["model_ready"] is True

    for path in ("/", "/poster.html", "/slides.html"):
        page = client.get(path)
        assert page.status_code == 200
        assert "GS1" in page.text


def test_modulo10_and_gs1_128_rules():
    from gs1_engine import inspect_gs1_number, parse_gs1_128

    valid_gtin = inspect_gs1_number("8935000102343", "GTIN")
    assert valid_gtin["valid"] is True
    assert valid_gtin["check_expected"] == 3
    assert valid_gtin["sum_s"] == 77
    assert "Việt Nam" in valid_gtin["country"]

    bad_gtin = inspect_gs1_number("8935000102349", "GTIN")
    assert bad_gtin["valid"] is False
    assert bad_gtin["check_provided"] == 9
    assert bad_gtin["check_expected"] == 3
    assert bad_gtin["fixed_code"] == "8935000102343"

    parsed = parse_gs1_128("(01)08935000102343(10)LOT2026(17)271231(414)8934567000017")
    assert parsed["parsed"] is True
    assert parsed["ais"]["01"]["validation"]["valid"] is True
    assert parsed["ais"]["10"]["value"] == "LOT2026"
    assert parsed["ais"]["414"]["validation"]["valid"] is True


def test_records_pagination_and_hitl_active_learning(client: TestClient):
    rec_res = client.get("/api/records?page=1&page_size=10")
    assert rec_res.status_code == 200
    rec_data = rec_res.json()
    assert rec_data["counts"]["total"] == 1248
    assert len(rec_data["items"]) == 10

    # Detail XML + EPCIS
    detail = client.get("/api/records/SKU-00121")
    assert detail.status_code == 200
    d_body = detail.json()
    assert "<catalogueItemNotification" in d_body["xml_payload"]
    assert d_body["epcis_payload"]["type"] == "ObjectEvent"

    # Resolve PROD-99823 / SKU-00123 via HITL Active Learning
    resolve = client.post(
        "/api/hitl/resolve",
        json={
            "sku": "SKU-00123",
            "gpc_code": "10000421",
            "gtin": "8935000102343",
            "brand": "LIX",
            "weight": "1.5kg",
            "variant": "Hương chanh",
            "packaging": "Chai",
            "learn": True,
        },
    )
    assert resolve.status_code == 200
    assert resolve.json()["updated"]["status"] == "manual"
    assert resolve.json()["updated"]["gpcCode"] == "10000421"
    assert resolve.json()["analytics"]["learned_overrides_count"] >= 1


def test_upload_csv_and_run_pipeline(client: TestClient):
    csv_content = (
        "ma_noi_bo,ten_san_pham_tho,ma_vach_gtin,danh_muc_cu_erp\n"
        "TEST-01,Sữa tươi tiệt trùng Vinamilk 1L hộp giấy,8935000102343,Sữa\n"
        "TEST-02,Nước mắm Chinsu cá cơm 500ml chai,8935000102349,Gia vị\n"
        "TEST-03,Thiết bị cảm biến IoT RFID UHF không xác định,8935000102343,Khác\n"
    ).encode("utf-8")

    up_res = client.post(
        "/api/upload/preview",
        files={"file": ("sample_test.csv", csv_content, "text/csv")},
    )
    assert up_res.status_code == 200
    up_body = up_res.json()
    assert up_body["row_count"] == 3
    assert up_body["suggested_mapping"]["desc"] == "ten_san_pham_tho"

    run_res = client.post(
        "/api/pipeline/run",
        json={
            "upload_id": up_body["upload_id"],
            "column_map": up_body["suggested_mapping"],
            "standard_target": "GPC",
        },
    )
    assert run_res.status_code == 200
    run_body = run_res.json()
    assert run_body["run_stats"]["total"] == 3
    assert run_body["run_stats"]["error"] == 1  # TEST-02 bad checksum
    assert run_body["run_stats"]["warning"] >= 1  # TEST-03 duplicate GTIN or unknown category


def test_exports_and_cross_reconcile(client: TestClient):
    for fmt in ("xlsx", "csv", "json", "xml"):
        exp = client.get(f"/api/export/{fmt}")
        assert exp.status_code == 200
        assert len(exp.content) > 50

    rec_res = client.post(
        "/api/reconcile",
        data={
            "csv_text": (
                "ma_sku_noi_bo,ma_gtin_13,ten_hang_hoa_tho\n"
                "SKU-00121,8935000102343,Sữa tươi 1L hộp (Vinamilk ít đường)\n"
                "NEW-999,8935000999993,Sản phẩm mới\n"
            )
        },
    )
    assert rec_res.status_code == 200
    summary = rec_res.json()["summary"]
    assert summary["matched"] == 1
    assert summary["new_sku"] == 1


def test_load_5k_inbound_and_run_pipeline(client: TestClient):
    load_res = client.post("/api/dataset/load", json={"mode": "inbound_5000"})
    assert load_res.status_code == 200
    staged = load_res.json()
    assert staged["row_count"] == 5000

    run_res = client.post(
        "/api/pipeline/run",
        json={
            "upload_id": staged["upload_id"],
            "column_map": staged["suggested_mapping"],
            "standard_target": "GPC",
        },
    )
    assert run_res.status_code == 200
    stats = run_res.json()["run_stats"]
    assert stats["total"] == 5000
    assert stats["error"] > 0
    assert stats["valid"] > 3500
