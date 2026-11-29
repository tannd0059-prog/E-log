"""
SQLite Persistence Layer for GS1 LogiAI Suite.

Implements relational storage matching the thesis schema:
- gpc_categories
- reconciliation_sessions
- skus
- human_feedback_logs
- learned_overrides
"""

from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any, Iterator

from gs1_engine import GPC_CATALOG, normalize_description

DEFAULT_DB_PATH = os.environ.get(
    "DATABASE_PATH",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "gs1_logiai.db"),
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


@contextmanager
def get_conn(db_path: str = DEFAULT_DB_PATH) -> Iterator[sqlite3.Connection]:
    """Yield a SQLite connection with Row factory and safe commit/rollback."""
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    """Create schema tables and seed canonical GS1 GPC categories."""
    with get_conn(db_path) as conn:
        conn.executescript(
            """
            PRAGMA journal_mode=WAL;

            CREATE TABLE IF NOT EXISTS gpc_categories (
                code TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                segment TEXT NOT NULL,
                family TEXT NOT NULL,
                class_name TEXT NOT NULL,
                brick TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS reconciliation_sessions (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                source_type TEXT NOT NULL,
                total_count INTEGER NOT NULL DEFAULT 0,
                initial_exceptions INTEGER NOT NULL DEFAULT 0,
                is_active INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS skus (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                seq INTEGER NOT NULL,
                sku TEXT NOT NULL,
                gtin TEXT DEFAULT '',
                sgtin TEXT DEFAULT '',
                desc TEXT NOT NULL,
                gpc_code TEXT NOT NULL,
                gpc_name TEXT NOT NULL,
                legacy_cat TEXT DEFAULT '',
                gln TEXT DEFAULT '',
                sscc TEXT DEFAULT '',
                attributes_json TEXT NOT NULL,
                confidence INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL,
                status_text TEXT NOT NULL,
                error_reason TEXT DEFAULT '',
                source TEXT DEFAULT 'Rule+ML'
            );

            CREATE INDEX IF NOT EXISTS idx_skus_session ON skus(session_id);
            CREATE INDEX IF NOT EXISTS idx_skus_status ON skus(session_id, status);
            CREATE INDEX IF NOT EXISTS idx_skus_sku ON skus(session_id, sku);

            CREATE TABLE IF NOT EXISTS human_feedback_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT NOT NULL,
                raw_desc TEXT NOT NULL,
                old_gpc TEXT DEFAULT '',
                new_gpc TEXT NOT NULL,
                old_gtin TEXT DEFAULT '',
                new_gtin TEXT DEFAULT '',
                attributes_json TEXT NOT NULL,
                action_type TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS learned_overrides (
                norm_desc TEXT PRIMARY KEY,
                raw_text TEXT NOT NULL,
                gpc_code TEXT NOT NULL,
                gpc_name TEXT NOT NULL,
                attributes_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );
            """
        )

        for code, meta in GPC_CATALOG.items():
            conn.execute(
                """
                INSERT OR REPLACE INTO gpc_categories (code, name, segment, family, class_name, brick)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    code,
                    meta["name"],
                    meta["segment"],
                    meta["family"],
                    meta["class_name"],
                    meta["brick"],
                ),
            )


def _row_to_record(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "sku": row["sku"],
        "gtin": row["gtin"] or "",
        "sgtin": row["sgtin"] or "",
        "desc": row["desc"],
        "gpcCode": row["gpc_code"],
        "gpcName": row["gpc_name"],
        "legacyCat": row["legacy_cat"] or "",
        "gln": row["gln"] or "",
        "sscc": row["sscc"] or "",
        "attributes": json.loads(row["attributes_json"]),
        "confidence": int(row["confidence"]),
        "status": row["status"],
        "statusText": row["status_text"],
        "errorReason": row["error_reason"] or "",
        "source": row["source"] or "Rule+ML",
    }


def save_session_records(
    session_id: str,
    name: str,
    source_type: str,
    records: list[dict[str, Any]],
    db_path: str = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    """Replace active workspace session with a newly loaded/classified batch of SKUs."""
    initial_exceptions = sum(
        1 for r in records if r.get("status") in ("warning", "error")
    )
    now = _utc_now()

    with get_conn(db_path) as conn:
        conn.execute("UPDATE reconciliation_sessions SET is_active = 0")
        conn.execute("DELETE FROM skus WHERE session_id = ?", (session_id,))
        conn.execute(
            """
            INSERT OR REPLACE INTO reconciliation_sessions
                (id, name, source_type, total_count, initial_exceptions, is_active, created_at)
            VALUES (?, ?, ?, ?, ?, 1, ?)
            """,
            (session_id, name, source_type, len(records), initial_exceptions, now),
        )

        rows_to_insert = [
            (
                session_id,
                idx,
                str(r.get("sku", "")),
                str(r.get("gtin", "")),
                str(r.get("sgtin", "")),
                str(r.get("desc", "")),
                str(r.get("gpcCode", "10000999")),
                str(r.get("gpcName", "Chưa phân loại")),
                str(r.get("legacyCat", "")),
                str(r.get("gln", "")),
                str(r.get("sscc", "")),
                json.dumps(r.get("attributes", []), ensure_ascii=False),
                int(r.get("confidence", 0)),
                str(r.get("status", "valid")),
                str(r.get("statusText", "Khớp chuẩn")),
                str(r.get("errorReason", "")),
                str(r.get("source", "Rule+ML")),
            )
            for idx, r in enumerate(records, start=1)
        ]

        conn.executemany(
            """
            INSERT INTO skus (
                session_id, seq, sku, gtin, sgtin, desc, gpc_code, gpc_name,
                legacy_cat, gln, sscc, attributes_json, confidence, status,
                status_text, error_reason, source
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows_to_insert,
        )

    return {
        "session_id": session_id,
        "name": name,
        "source_type": source_type,
        "total_count": len(records),
        "initial_exceptions": initial_exceptions,
        "created_at": now,
    }


def get_active_session_meta(db_path: str = DEFAULT_DB_PATH) -> dict[str, Any] | None:
    """Return metadata for the currently active workspace session."""
    with get_conn(db_path) as conn:
        row = conn.execute(
            """
            SELECT id, name, source_type, total_count, initial_exceptions, created_at
            FROM reconciliation_sessions
            WHERE is_active = 1
            ORDER BY created_at DESC
            LIMIT 1
            """
        ).fetchone()
        return dict(row) if row else None


def get_all_session_records(db_path: str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Return all SKU records in the active session ordered by sequence."""
    meta = get_active_session_meta(db_path)
    if not meta:
        return []
    with get_conn(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM skus WHERE session_id = ? ORDER BY seq ASC",
            (meta["id"],),
        ).fetchall()
        return [_row_to_record(r) for r in rows]


def query_records(
    status: str = "all",
    min_confidence: int = 0,
    search: str = "",
    page: int = 1,
    page_size: int = 10,
    db_path: str = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    """Query paginated, filtered records and global status counters from active session."""
    meta = get_active_session_meta(db_path)
    if not meta:
        return {
            "items": [],
            "total_filtered": 0,
            "page": 1,
            "page_size": page_size,
            "total_pages": 1,
            "counts": {"total": 0, "valid": 0, "warning": 0, "error": 0, "manual": 0, "exceptions": 0},
        }

    sid = meta["id"]
    with get_conn(db_path) as conn:
        count_rows = conn.execute(
            "SELECT status, COUNT(*) AS cnt FROM skus WHERE session_id = ? GROUP BY status",
            (sid,),
        ).fetchall()
        counts_map = {"valid": 0, "warning": 0, "error": 0, "manual": 0}
        for cr in count_rows:
            if cr["status"] in counts_map:
                counts_map[cr["status"]] = int(cr["cnt"])
        total_all = sum(counts_map.values())
        counts = {
            "total": total_all,
            **counts_map,
            "exceptions": counts_map["warning"] + counts_map["error"],
        }

        where_clauses = ["session_id = ?", "confidence >= ?"]
        params: list[Any] = [sid, int(min_confidence)]

        if status and status != "all":
            where_clauses.append("status = ?")
            params.append(status)

        term = search.strip()
        if term:
            like = f"%{term}%"
            where_clauses.append(
                "(sku LIKE ? OR desc LIKE ? OR gpc_name LIKE ? OR gpc_code LIKE ? OR gtin LIKE ?)"
            )
            params.extend([like, like, like, like, like])

        where_sql = " AND ".join(where_clauses)
        total_filtered = int(
            conn.execute(
                f"SELECT COUNT(*) FROM skus WHERE {where_sql}", params
            ).fetchone()[0]
        )

        safe_size = max(1, min(200, int(page_size)))
        total_pages = max(1, (total_filtered + safe_size - 1) // safe_size)
        safe_page = max(1, min(int(page), total_pages))
        offset = (safe_page - 1) * safe_size

        rows = conn.execute(
            f"SELECT * FROM skus WHERE {where_sql} ORDER BY seq ASC LIMIT ? OFFSET ?",
            [*params, safe_size, offset],
        ).fetchall()

        return {
            "items": [_row_to_record(r) for r in rows],
            "total_filtered": total_filtered,
            "page": safe_page,
            "page_size": safe_size,
            "total_pages": total_pages,
            "counts": counts,
            "session": meta,
        }


def get_record_by_sku(sku: str, db_path: str = DEFAULT_DB_PATH) -> dict[str, Any] | None:
    """Fetch a single SKU record from the active session."""
    meta = get_active_session_meta(db_path)
    if not meta:
        return None
    with get_conn(db_path) as conn:
        row = conn.execute(
            "SELECT * FROM skus WHERE session_id = ? AND sku = ? LIMIT 1",
            (meta["id"], sku),
        ).fetchone()
        return _row_to_record(row) if row else None


def resolve_sku_record(
    sku: str,
    new_gpc_code: str,
    new_gpc_name: str,
    new_gtin: str,
    attributes: list[dict[str, str]],
    learn: bool = True,
    db_path: str = DEFAULT_DB_PATH,
) -> dict[str, Any] | None:
    """Update a SKU after HITL review, log feedback, and save Active Learning override."""
    meta = get_active_session_meta(db_path)
    if not meta:
        return None

    now = _utc_now()
    attrs_json = json.dumps(attributes, ensure_ascii=False)

    with get_conn(db_path) as conn:
        row = conn.execute(
            "SELECT * FROM skus WHERE session_id = ? AND sku = ? LIMIT 1",
            (meta["id"], sku),
        ).fetchone()
        if not row:
            return None

        old_gpc = row["gpc_code"]
        old_gtin = row["gtin"] or ""
        raw_desc = row["desc"]
        final_gtin = new_gtin.strip() if new_gtin.strip() else old_gtin

        conn.execute(
            """
            UPDATE skus
            SET gpc_code = ?,
                gpc_name = ?,
                gtin = ?,
                attributes_json = ?,
                status = 'manual',
                status_text = 'Đã can thiệp thủ công (Khớp GS1)',
                confidence = 99,
                error_reason = '',
                source = 'Human-in-the-Loop'
            WHERE id = ?
            """,
            (new_gpc_code, new_gpc_name, final_gtin, attrs_json, row["id"]),
        )

        conn.execute(
            """
            INSERT INTO human_feedback_logs
                (sku, raw_desc, old_gpc, new_gpc, old_gtin, new_gtin, attributes_json, action_type, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'HITL_OVERRIDE', ?)
            """,
            (sku, raw_desc, old_gpc, new_gpc_code, old_gtin, final_gtin, attrs_json, now),
        )

        if learn:
            norm_desc = normalize_description(raw_desc)
            conn.execute(
                """
                INSERT OR REPLACE INTO learned_overrides
                    (norm_desc, raw_text, gpc_code, gpc_name, attributes_json, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (norm_desc, raw_desc, new_gpc_code, new_gpc_name, attrs_json, now),
            )

        updated = conn.execute("SELECT * FROM skus WHERE id = ?", (row["id"],)).fetchone()
        return _row_to_record(updated)


def batch_fix_checksums(db_path: str = DEFAULT_DB_PATH) -> int:
    """Fix all GTIN Modulo 10 checksum error records in the active session."""
    from gs1_engine import inspect_gs1_number

    meta = get_active_session_meta(db_path)
    if not meta:
        return 0

    now = _utc_now()
    fixed_count = 0
    with get_conn(db_path) as conn:
        rows = conn.execute(
            """
            SELECT * FROM skus
            WHERE session_id = ? AND (status = 'error' OR error_reason LIKE '%Modulo 10%' OR error_reason LIKE '%Checksum%')
            """,
            (meta["id"],),
        ).fetchall()

        for row in rows:
            gtin = row["gtin"] or ""
            info = inspect_gs1_number(gtin, "GTIN")
            if info["fixed_code"] and len(info["fixed_code"]) in (8, 12, 13, 14):
                fixed_gtin = info["fixed_code"]
            else:
                num = "".join(c for c in row["sku"] if c.isdigit()) or "1"
                prefix12 = f"8935001{int(num) % 100000:05d}"
                fixed_gtin = inspect_gs1_number(prefix12, "GTIN")["fixed_code"]

            conn.execute(
                """
                UPDATE skus
                SET gtin = ?,
                    status = 'manual',
                    status_text = 'Đã sửa Checksum GTIN (Batch)',
                    confidence = 99,
                    error_reason = '',
                    source = 'Rule Engine Auto-Fix'
                WHERE id = ?
                """,
                (fixed_gtin, row["id"]),
            )
            conn.execute(
                """
                INSERT INTO human_feedback_logs
                    (sku, raw_desc, old_gpc, new_gpc, old_gtin, new_gtin, attributes_json, action_type, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, 'BATCH_CHECKSUM_FIX', ?)
                """,
                (
                    row["sku"],
                    row["desc"],
                    row["gpc_code"],
                    row["gpc_code"],
                    gtin,
                    fixed_gtin,
                    row["attributes_json"],
                    now,
                ),
            )
            fixed_count += 1

    return fixed_count


def get_learned_overrides(db_path: str = DEFAULT_DB_PATH) -> dict[str, dict[str, str]]:
    """Return all learned Active Learning overrides keyed by normalized description."""
    with get_conn(db_path) as conn:
        rows = conn.execute("SELECT * FROM learned_overrides ORDER BY updated_at DESC").fetchall()
        return {
            r["norm_desc"]: {
                "raw_text": r["raw_text"],
                "gpc_code": r["gpc_code"],
                "gpc_name": r["gpc_name"],
                "updated_at": r["updated_at"],
            }
            for r in rows
        }


def get_feedback_logs(limit: int = 30, db_path: str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Return recent HITL override audit logs."""
    with get_conn(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM human_feedback_logs ORDER BY id DESC LIMIT ?",
            (int(limit),),
        ).fetchall()
        return [dict(r) for r in rows]
