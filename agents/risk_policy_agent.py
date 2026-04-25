from __future__ import annotations

from graph.state import InvoiceState


MAX_AUTO_PAYMENT = 500.0


def risk_policy_agent(state: InvoiceState) -> InvoiceState:
    invoice = state["invoice"]
    validation = state["validated_invoice"]

    approval_required = (
        invoice["amount"] > MAX_AUTO_PAYMENT
        or invoice["is_new_vendor"]
        or not validation["vendor_verified"]
    )
    risk_flag = validation["anomaly_flag"] or validation["duplicate"] or (invoice["amount"] > 10000)

    return {
        **state,
        "risk_flag": risk_flag,
        "approval_required": approval_required,
    }
