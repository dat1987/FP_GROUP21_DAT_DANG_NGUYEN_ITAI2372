from __future__ import annotations

from graph.state import InvoiceState, ValidatedInvoice
from tools.invoice_tools import check_duplicate_invoice, is_suspicious_invoice, verify_vendor


def validation_agent(state: InvoiceState) -> InvoiceState:
    invoice = state["invoice"]
    duplicate = check_duplicate_invoice(invoice["id"])
    vendor_verified = verify_vendor(invoice["vendor_name"], invoice["is_new_vendor"])
    anomaly = is_suspicious_invoice(invoice["amount"], invoice["due_date"])

    valid = not duplicate and vendor_verified and not anomaly
    notes = []
    if duplicate:
        notes.append("Duplicate invoice detected.")
    if not vendor_verified:
        notes.append("Vendor verification failed.")
    if anomaly:
        notes.append("Invoice anomaly detected.")

    validated_invoice: ValidatedInvoice = {
        "valid": valid,
        "duplicate": duplicate,
        "vendor_verified": vendor_verified,
        "anomaly_flag": anomaly,
        "notes": " ".join(notes) if notes else "Invoice passed validation checks.",
    }

    return {
        **state,
        "validated_invoice": validated_invoice,
    }
