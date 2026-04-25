from __future__ import annotations

import logging
import time

from graph.state import InvoiceState
from tools.payment_tools import stripe_payment_api

logger = logging.getLogger(__name__)


def execution_agent(state: InvoiceState) -> InvoiceState:
    invoice = state["invoice"]
    method = state["payment_method"]
    max_attempts = 3

    for attempt in range(1, max_attempts + 1):
        try:
            payment_status = stripe_payment_api(
                invoice_id=invoice["id"],
                amount=invoice["amount"],
                method=method,
            )
            logger.info("payment_success invoice_id=%s attempt=%s", invoice["id"], attempt)
            return {**state, "payment_status": payment_status}
        except Exception as exc:
            logger.warning("payment_retry invoice_id=%s attempt=%s error=%s", invoice["id"], attempt, exc)
            if attempt == max_attempts:
                return {**state, "payment_status": "failed_after_retries"}
            time.sleep(0.5 * attempt)

    return {**state, "payment_status": "failed_after_retries"}
