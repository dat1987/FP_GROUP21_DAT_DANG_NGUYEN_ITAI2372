from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from agents.decision_agent import decision_agent
from agents.execution_agent import execution_agent
from agents.human_node import human_node
from agents.optimization_agent import optimization_agent
from agents.payment_method_agent import payment_method_agent
from agents.risk_policy_agent import risk_policy_agent
from agents.urgency_agent import urgency_agent
from agents.validation_agent import validation_agent
from graph.state import InvoiceState


def _route_after_decision(state: InvoiceState) -> str:
    invoice = state["invoice"]
    human_required = (
        state["confidence_score"] < 0.8
        or invoice["amount"] > 500
        or invoice["is_new_vendor"]
        or state.get("approval_required", False)
    )
    return "human_node" if human_required else "execution_agent"


def build_workflow():
    graph = StateGraph(InvoiceState)
    graph.add_node("validation_agent", validation_agent)
    graph.add_node("urgency_agent", urgency_agent)
    graph.add_node("optimization_agent", optimization_agent)
    graph.add_node("payment_method_agent", payment_method_agent)
    graph.add_node("risk_agent", risk_policy_agent)
    graph.add_node("decision_agent", decision_agent)
    graph.add_node("human_node", human_node)
    graph.add_node("execution_agent", execution_agent)

    graph.add_edge(START, "validation_agent")
    graph.add_edge("validation_agent", "urgency_agent")
    graph.add_edge("urgency_agent", "optimization_agent")
    graph.add_edge("optimization_agent", "payment_method_agent")
    graph.add_edge("payment_method_agent", "risk_agent")
    graph.add_edge("risk_agent", "decision_agent")
    graph.add_conditional_edges(
        "decision_agent",
        _route_after_decision,
        {"human_node": "human_node", "execution_agent": "execution_agent"},
    )
    graph.add_edge("human_node", END)
    graph.add_edge("execution_agent", END)
    return graph.compile()
