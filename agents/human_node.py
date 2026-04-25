from __future__ import annotations

from graph.state import InvoiceState


def human_node(state: InvoiceState) -> InvoiceState:
    # In production this would dispatch to Slack/Jira/approval queue.
    return {
        **state,
        "payment_status": "pending_human_approval",
    }
