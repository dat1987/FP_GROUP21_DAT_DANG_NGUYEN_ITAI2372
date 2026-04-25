from __future__ import annotations

import logging
from datetime import date, datetime

logger = logging.getLogger(__name__)


def check_duplicate_invoice(invoice_id: int) -> bool:
    """Mock duplicate check against a known set and simple rule."""
    known_duplicates = {9001, 9002}
    is_duplicate = invoice_id in known_duplicates
    logger.info("duplicate_check invoice_id=%s duplicate=%s", invoice_id, is_duplicate)
    return is_duplicate


def verify_vendor(vendor_name: str, is_new_vendor: bool) -> bool:
    """Mock vendor verification and whitelist check."""
    trusted_vendors = {"acme supplies", "prime logistics", "cloud infra ltd"}
    verified = vendor_name.strip().lower() in trusted_vendors and not is_new_vendor
    logger.info("vendor_verification vendor=%s verified=%s", vendor_name, verified)
    return verified


def is_suspicious_invoice(amount: float, due_date: str) -> bool:
    """Very basic anomaly heuristic; replace with model-based scoring in production."""
    parsed_due = datetime.strptime(due_date, "%Y-%m-%d").date()
    days_until_due = (parsed_due - date.today()).days
    suspicious = amount > 15000 or days_until_due < 0
    logger.info(
        "suspicious_check amount=%s due_date=%s suspicious=%s",
        amount,
        due_date,
        suspicious,
    )
    return suspicious
