from __future__ import annotations

from graph.state import InvoiceState
from tools.payment_tools import compute_optimal_payment_date, get_cashflow_forecast


def optimization_agent(state: InvoiceState) -> InvoiceState:
    invoice = state["invoice"]
    optimal = compute_optimal_payment_date(
        due_date=invoice["due_date"],
        early_discount_percent=invoice["early_discount_percent"],
    )
    forecast = get_cashflow_forecast(optimal)
    if forecast < invoice["amount"]:
        optimal = invoice["due_date"]

    return {**state, "optimal_payment_date": optimal}
