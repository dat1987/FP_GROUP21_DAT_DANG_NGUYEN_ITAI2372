from __future__ import annotations

import json
import logging
from datetime import date, timedelta

from graph.state import InvoiceState
from graph.workflow import build_workflow
from tools.metrics import MetricsTracker
from tools.payment_tools import calculate_cashback


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def run_example() -> dict[str, object]:
    tracker = MetricsTracker(total=1)
    app = build_workflow()
    sample_state: InvoiceState = {
        "invoice": {
            "id": 101,
            "vendor_id": 11,
            "vendor_name": "Acme Supplies",
            "amount": 420.0,
            "due_date": (date.today() + timedelta(days=6)).isoformat(),
            "early_discount_percent": 2.0,
            "is_new_vendor": False,
        },
        "audit_log": [],
    }

    result = app.invoke(sample_state)
    if result.get("payment_status") == "succeeded":
        tracker.automated += 1
        tracker.cost_saved += calculate_cashback(sample_state["invoice"]["amount"])
    if result.get("approval_required"):
        tracker.approvals += 1
    if result.get("payment_status") == "failed_after_retries":
        tracker.payment_errors += 1

    response = {
        "decision": result.get("decision", "schedule"),
        "payment_date": result.get("optimal_payment_date", sample_state["invoice"]["due_date"]),
        "payment_method": result.get("payment_method", "ach"),
        "confidence": round(float(result.get("confidence_score", 0.0)), 2),
        "reasoning": result.get("reasoning", "No reasoning available."),
        "payment_status": result.get("payment_status", "unknown"),
        "metrics": tracker.as_dict(),
    }
    logger.info("workflow_result=%s", response)
    return response


if __name__ == "__main__":
    print(json.dumps(run_example(), indent=2))
