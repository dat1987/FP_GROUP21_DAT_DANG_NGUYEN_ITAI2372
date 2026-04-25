from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Generator

import psycopg


@contextmanager
def get_connection() -> Generator[psycopg.Connection, None, None]:
    dsn = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/invoice_ai")
    conn = psycopg.connect(dsn)
    try:
        yield conn
    finally:
        conn.close()
