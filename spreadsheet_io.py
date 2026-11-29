"""
Spreadsheet & GS1 Export Utilities (CSV, XLSX, JSON, GS1 GDSN 3.5 XML).

Includes a pure-Python ZIP/XML XLSX reader fallback when openpyxl is not installed,
plus styled Excel output via xlsxwriter.
"""

from __future__ import annotations

import csv
import io
import json
import re
import zipfile
from typing import Any
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape


def decode_csv_bytes(raw_bytes: bytes) -> str:
    """Decode CSV bytes safely across UTF-8-SIG, UTF-8, Windows-1258, and Latin-1."""
    for enc in ("utf-8-sig", "utf-8", "cp1258", "cp1252", "latin-1"):
        try:
            return raw_bytes.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw_bytes.decode("utf-8", errors="replace")


def parse_csv_bytes(raw_bytes: bytes) -> tuple[list[str], list[dict[str, Any]]]:
    """Parse CSV bytes into (headers, row_dicts)."""
    text = decode_csv_bytes(raw_bytes)
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        return [], []

    # Detect delimiter cleanly (, vs ;)
    sample = "\n".join(lines[:5])
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        delimiter = dialect.delimiter
    except csv.Error:
        delimiter = ","

    reader = csv.DictReader(io.StringIO("\n".join(lines)), delimiter=delimiter)
    headers = [str(h).strip() for h in (reader.fieldnames or []) if h is not None]
    rows: list[dict[str, Any]] = []
    for row in reader:
        cleaned = {
            str(k).strip(): ("" if v is None else str(v).strip())
            for k, v in row.items()
            if k is not None
        }
        if any(cleaned.values()):
            rows.append(cleaned)
    return headers, rows


def _col_ref_to_index(ref: str) -> int:
    """Convert Excel cell reference like 'AB12' to 0-based column index."""
    letters = "".join(ch for ch in ref if ch.isalpha()).upper()
    idx = 0
    for ch in letters:
        idx = idx * 26 + (ord(ch) - ord("A") + 1)
    return max(0, idx - 1)


def _parse_xlsx_fallback(raw_bytes: bytes) -> tuple[list[str], list[dict[str, Any]]]:
    """Zero-dependency XLSX parser reading xl/sharedStrings.xml and first worksheet."""
    with zipfile.ZipFile(io.BytesIO(raw_bytes), "r") as zf:
        names = set(zf.namelist())
        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in names:
            ss_root = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in ss_root.iter():
                if si.tag.endswith("}si") or si.tag == "si":
                    parts = [t.text or "" for t in si.iter() if t.tag.endswith("}t") or t.tag == "t"]
                    shared_strings.append("".join(parts))

        sheet_path = "xl/worksheets/sheet1.xml"
        if sheet_path not in names:
            sheet_candidates = sorted(n for n in names if re.match(r"xl/worksheets/sheet\d+\.xml", n))
            if not sheet_candidates:
                return [], []
            sheet_path = sheet_candidates[0]

        ws_root = ET.fromstring(zf.read(sheet_path))
        matrix: list[list[str]] = []
        max_cols = 0

        for row_el in ws_root.iter():
            if not (row_el.tag.endswith("}row") or row_el.tag == "row"):
                continue
            row_cells: dict[int, str] = {}
            next_col = 0
            for cell_el in row_el:
                if not (cell_el.tag.endswith("}c") or cell_el.tag == "c"):
                    continue
                ref = cell_el.attrib.get("r", "")
                col_idx = _col_ref_to_index(ref) if ref else next_col
                next_col = col_idx + 1
                ctype = cell_el.attrib.get("t", "")
                val = ""

                if ctype == "inlineStr":
                    val = "".join(
                        t.text or "" for t in cell_el.iter() if t.tag.endswith("}t") or t.tag == "t"
                    )
                else:
                    v_el = next(
                        (ch for ch in cell_el if ch.tag.endswith("}v") or ch.tag == "v"),
                        None,
                    )
                    if v_el is not None and v_el.text is not None:
                        raw_v = v_el.text
                        if ctype == "s":
                            try:
                                val = shared_strings[int(raw_v)]
                            except (ValueError, IndexError):
                                val = raw_v
                        else:
                            val = raw_v
                row_cells[col_idx] = val.strip()
                max_cols = max(max_cols, col_idx + 1)

            if row_cells:
                row_list = [row_cells.get(c, "") for c in range(max_cols)]
                matrix.append(row_list)

    if not matrix:
        return [], []

    headers = [h or f"col_{i + 1}" for i, h in enumerate(matrix[0])]
    rows: list[dict[str, Any]] = []
    for raw_row in matrix[1:]:
        padded = raw_row + [""] * max(0, len(headers) - len(raw_row))
        row_dict = {headers[i]: padded[i] for i in range(len(headers))}
        if any(row_dict.values()):
            rows.append(row_dict)
    return headers, rows


def parse_spreadsheet_bytes(filename: str, raw_bytes: bytes) -> tuple[list[str], list[dict[str, Any]]]:
    """Parse uploaded CSV or XLSX bytes into (headers, row_dicts)."""
    lower = filename.lower()
    if lower.endswith((".xlsx", ".xlsm")):
        try:
            import openpyxl  # type: ignore

            wb = openpyxl.load_workbook(io.BytesIO(raw_bytes), read_only=True, data_only=True)
            ws = wb.active
            rows_iter = ws.iter_rows(values_only=True)
            header_row = next(rows_iter, None)
            if not header_row:
                return [], []
            headers = [
                str(h).strip() if h is not None else f"col_{i + 1}"
                for i, h in enumerate(header_row)
            ]
            rows: list[dict[str, Any]] = []
            for r in rows_iter:
                row_dict = {
                    headers[i]: ("" if i >= len(r) or r[i] is None else str(r[i]).strip())
                    for i in range(len(headers))
                }
                if any(row_dict.values()):
                    rows.append(row_dict)
            wb.close()
            return headers, rows
        except ImportError:
            return _parse_xlsx_fallback(raw_bytes)
    return parse_csv_bytes(raw_bytes)


def suggest_column_mapping(headers: list[str]) -> dict[str, str]:
    """Heuristically map Vietnamese/English input columns to canonical GS1 pipeline fields."""
    targets = {
        "desc": ["ten_san_pham", "ten_hang_hoa", "ten_sp", "desc", "mo_ta", "name", "product"],
        "sku": ["ma_noi_bo", "ma_sku", "sku", "ma_don", "code", "id", "item"],
        "gtin": ["ma_vach", "gtin", "barcode", "ean", "ma_gtin"],
        "legacy": ["danh_muc_cu", "nhom_legacy", "nhom_cu", "danh_muc", "category", "legacy", "cat"],
    }
    mapping: dict[str, str] = {}
    for key, keywords in targets.items():
        matched = ""
        for kw in keywords:
            for h in headers:
                if kw in h.lower():
                    matched = h
                    break
            if matched:
                break
        mapping[key] = matched or (headers[0] if headers else "")
    return mapping


def _attr_val(record: dict[str, Any], *keys: str, default: str = "") -> str:
    for a in record.get("attributes") or []:
        k = str(a.get("key", "")).lower()
        if any(target.lower() in k for target in keys):
            return str(a.get("val", default))
    return default


def export_records_csv(records: list[dict[str, Any]]) -> bytes:
    """Export classified records to UTF-8-SIG CSV bytes."""
    buf = io.StringIO()
    fieldnames = [
        "ma_sku_noi_bo",
        "ma_gtin_13",
        "ten_hang_hoa_tho",
        "nhom_gpc_ma",
        "nhom_gpc_ten",
        "thuong_hieu",
        "dung_tich_khoi_luong",
        "bien_the",
        "quy_cach_dong_goi",
        "do_tin_cay_ai",
        "trang_thai",
        "chi_tiet_loi",
        "nguon_xu_ly",
    ]
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    for r in records:
        writer.writerow(
            {
                "ma_sku_noi_bo": r.get("sku", ""),
                "ma_gtin_13": r.get("gtin", ""),
                "ten_hang_hoa_tho": r.get("desc", ""),
                "nhom_gpc_ma": r.get("gpcCode", ""),
                "nhom_gpc_ten": r.get("gpcName", ""),
                "thuong_hieu": _attr_val(r, "thương hiệu", "brand"),
                "dung_tich_khoi_luong": _attr_val(r, "quy cách", "trọng lượng", "thể tích", "kl"),
                "bien_the": _attr_val(r, "biến thể", "mùi", "hương"),
                "quy_cach_dong_goi": _attr_val(r, "đóng gói", "bao bì"),
                "do_tin_cay_ai": r.get("confidence", 0),
                "trang_thai": r.get("statusText", r.get("status", "")),
                "chi_tiet_loi": r.get("errorReason", ""),
                "nguon_xu_ly": r.get("source", ""),
            }
        )
    return buf.getvalue().encode("utf-8-sig")


def export_records_json(records: list[dict[str, Any]]) -> bytes:
    """Export classified records to pretty UTF-8 JSON bytes."""
    return json.dumps(records, ensure_ascii=False, indent=2).encode("utf-8")


def export_records_gdsn_xml(records: list[dict[str, Any]], max_items: int = 2000) -> bytes:
    """Export classified records to GS1 GDSN 3.5 XML batch payload."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<catalogueItemNotification messageVersionID="3.5">',
        f'  <documentCount>{min(len(records), max_items)}</documentCount>',
    ]
    for r in records[:max_items]:
        brand = _attr_val(r, "thương hiệu", "brand", default="N/A")
        net = _attr_val(r, "quy cách", "trọng lượng", "thể tích", "kl", default="N/A")
        lines.extend(
            [
                "  <tradeItem>",
                f"    <gtin>{escape(str(r.get('gtin') or ''))}</gtin>",
                f'    <additionalTradeItemIdentification additionalTradeItemIdentificationTypeCode="SUPPLIER_ASSIGNED">{escape(str(r.get("sku") or ""))}</additionalTradeItemIdentification>',
                f"    <gpcCategoryCode>{escape(str(r.get('gpcCode') or '10000999'))}</gpcCategoryCode>",
                f"    <gpcCategoryName>{escape(str(r.get('gpcName') or ''))}</gpcCategoryName>",
                f"    <tradeItemDescription>{escape(str(r.get('desc') or ''))}</tradeItemDescription>",
                f"    <brandName>{escape(brand)}</brandName>",
                f"    <netContent>{escape(net)}</netContent>",
                f"    <confidenceScore>{int(r.get('confidence', 0))}</confidenceScore>",
                f"    <validationStatus>{escape(str(r.get('status') or '').upper())}</validationStatus>",
                "  </tradeItem>",
            ]
        )
    lines.append("</catalogueItemNotification>")
    return "\n".join(lines).encode("utf-8")


def export_records_xlsx(records: list[dict[str, Any]], analytics: dict[str, Any]) -> bytes:
    """Export classified records and KPI report into a styled Excel workbook (.xlsx)."""
    import xlsxwriter

    output = io.BytesIO()
    workbook = xlsxwriter.Workbook(output, {"in_memory": True})

    header_fmt = workbook.add_format(
        {
            "bold": True,
            "font_color": "#FFFFFF",
            "bg_color": "#002C6C",
            "align": "center",
            "valign": "vcenter",
            "border": 1,
        }
    )
    cell_fmt = workbook.add_format({"border": 1, "valign": "vcenter"})
    valid_fmt = workbook.add_format({"border": 1, "bg_color": "#DCFCE7", "font_color": "#166534", "bold": True})
    warn_fmt = workbook.add_format({"border": 1, "bg_color": "#FEF3C7", "font_color": "#92400E", "bold": True})
    err_fmt = workbook.add_format({"border": 1, "bg_color": "#FEE2E2", "font_color": "#991B1B", "bold": True})
    manual_fmt = workbook.add_format({"border": 1, "bg_color": "#E0E7FF", "font_color": "#3730A3", "bold": True})

    ws = workbook.add_worksheet("Master_Data_GS1")
    headers = [
        "Mã SKU",
        "Mã GTIN-13",
        "Mô tả hàng hóa gốc",
        "Mã GPC Brick",
        "Tên GPC Brick",
        "Thương hiệu",
        "Quy cách / KL",
        "Biến thể",
        "Đóng gói",
        "Độ tin cậy (%)",
        "Trạng thái",
        "Chi tiết lỗi / Ghi chú",
    ]
    widths = [14, 16, 46, 14, 32, 16, 14, 18, 16, 14, 24, 42]
    for col_idx, (h, w) in enumerate(zip(headers, widths)):
        ws.write(0, col_idx, h, header_fmt)
        ws.set_column(col_idx, col_idx, w)
    ws.set_row(0, 26)
    ws.freeze_panes(1, 0)

    status_fmt_map = {
        "valid": valid_fmt,
        "warning": warn_fmt,
        "error": err_fmt,
        "manual": manual_fmt,
    }

    for row_idx, r in enumerate(records, start=1):
        st = r.get("status", "valid")
        st_fmt = status_fmt_map.get(st, cell_fmt)
        ws.write(row_idx, 0, r.get("sku", ""), cell_fmt)
        ws.write(row_idx, 1, r.get("gtin", ""), cell_fmt)
        ws.write(row_idx, 2, r.get("desc", ""), cell_fmt)
        ws.write(row_idx, 3, r.get("gpcCode", ""), cell_fmt)
        ws.write(row_idx, 4, r.get("gpcName", ""), cell_fmt)
        ws.write(row_idx, 5, _attr_val(r, "thương hiệu", "brand"), cell_fmt)
        ws.write(row_idx, 6, _attr_val(r, "quy cách", "trọng lượng", "thể tích", "kl"), cell_fmt)
        ws.write(row_idx, 7, _attr_val(r, "biến thể", "mùi", "hương"), cell_fmt)
        ws.write(row_idx, 8, _attr_val(r, "đóng gói", "bao bì"), cell_fmt)
        ws.write(row_idx, 9, int(r.get("confidence", 0)), cell_fmt)
        ws.write(row_idx, 10, r.get("statusText", st), st_fmt)
        ws.write(row_idx, 11, r.get("errorReason", ""), cell_fmt)

    # Sheet 2: KPIs Summary
    kpi_ws = workbook.add_worksheet("KPIs_Bao_Cao")
    kpi_ws.set_column(0, 0, 34)
    kpi_ws.set_column(1, 1, 24)
    kpi_ws.write(0, 0, "Chỉ Số Đánh Giá GS1 LogiAI", header_fmt)
    kpi_ws.write(0, 1, "Giá Trị", header_fmt)

    kpis = analytics.get("kpis", {})
    counts = analytics.get("counts", {})
    summary_rows = [
        ("Tổng số SKU xử lý", counts.get("total", len(records))),
        ("Khớp chuẩn GS1 (Valid)", counts.get("valid", 0)),
        ("Đã can thiệp thủ công (HITL)", counts.get("manual", 0)),
        ("Cảnh báo ngoại lệ (Warning)", counts.get("warning", 0)),
        ("Lỗi định dạng GTIN (Error)", counts.get("error", 0)),
        ("Accuracy (%)", f"{kpis.get('accuracy', 0)}%"),
        ("F1-Score (%)", f"{kpis.get('f1_score', 0)}%"),
        ("Precision (%)", f"{kpis.get('precision', 0)}%"),
        ("Recall (%)", f"{kpis.get('recall', 0)}%"),
        ("Tỷ lệ tự động hóa (%)", f"{kpis.get('automation_rate', 0)}%"),
        ("Tốc độ xử lý / SKU", kpis.get("speed_label", "12 ms")),
    ]
    for r_i, (label, val) in enumerate(summary_rows, start=1):
        kpi_ws.write(r_i, 0, label, cell_fmt)
        kpi_ws.write(r_i, 1, val, cell_fmt)

    workbook.close()
    return output.getvalue()
