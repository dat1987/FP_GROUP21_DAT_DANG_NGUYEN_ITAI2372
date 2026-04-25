from __future__ import annotations

from datetime import date, datetime

from graph.state import InvoiceState


def urgency_agent(state: InvoiceState) -> InvoiceState:
    invoice = state["invoice"]
    due_date = datetime.strptime(invoice["due_date"], "%Y-%m-%d").date()
    days_until_due = (due_date - date.today()).days

    due_component = max(0, min(100, 100 - (days_until_due * 7)))
    criticality_component = 0
    if invoice["vendor_name"].lower() in {"cloud infra ltd", "prime logistics"}:
        criticality_component = 20

    urgency_score = max(0, min(100, due_component + criticality_component))
    return {**state, "urgency_score": urgency_score}
