from __future__ import annotations

from datetime import datetime
from typing import Any

from db.connection import get_connection


def log_payment(invoice_id: int, method: str, status: str) -> None:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO payments (invoice_id, method, status, executed_at)
                VALUES (%s, %s, %s, %s)
                """,
                (invoice_id, method, status, datetime.utcnow()),
            )
        conn.commit()


def fetch_vendor(vendor_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, name, criticality_score, payment_preference FROM vendors WHERE id = %s",
                (vendor_id,),
            )
            row = cur.fetchone()
            if not row:
                return None
            return {
                "id": row[0],
                "name": row[1],
                "criticality_score": row[2],
                "payment_preference": row[3],
            }
