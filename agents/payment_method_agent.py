from __future__ import annotations

from graph.state import InvoiceState
from tools.payment_tools import calculate_cashback


def payment_method_agent(state: InvoiceState) -> InvoiceState:
    invoice = state["invoice"]
    amount = invoice["amount"]
    cashback = calculate_cashback(amount)
    card_fee = round(amount * 0.018, 2)
    method = "card" if cashback > card_fee else "ach"
    return {**state, "payment_method": method}
