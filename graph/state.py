from __future__ import annotations

from datetime import date
from typing import Any, TypedDict


class Invoice(TypedDict):
    id: int
    vendor_id: int
    vendor_name: str
    amount: float
    due_date: str
    early_discount_percent: float
    is_new_vendor: bool


class ValidatedInvoice(TypedDict):
    valid: bool
    duplicate: bool
    vendor_verified: bool
    anomaly_flag: bool
    notes: str


class InvoiceState(TypedDict, total=False):
    invoice: Invoice
    validated_invoice: ValidatedInvoice
    urgency_score: int
    optimal_payment_date: str
    payment_method: str
    risk_flag: bool
    approval_required: bool
    decision: str
    reasoning: str
    confidence_score: float
    payment_status: str
    metrics: dict[str, float]
    audit_log: list[dict[str, Any]]
    human_required: bool
    current_date: date
