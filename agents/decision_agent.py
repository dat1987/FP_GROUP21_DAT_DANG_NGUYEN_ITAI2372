from __future__ import annotations

import json
import os
from typing import Any

from langchain_core.messages import AIMessage
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_openai import ChatOpenAI

from graph.state import InvoiceState


def _mock_llm(payload: dict[str, Any]) -> AIMessage:
    """Fallback deterministic model when no API key is available."""
    amount = payload["amount"]
    urgency = payload["urgency_score"]
    risk = payload["risk_flag"]
    approval_required = payload["approval_required"]

    if risk:
        decision = "delay"
        confidence = 0.78
        reasoning = "Risk signal detected; payment is delayed pending additional checks."
    elif urgency >= 75 and not approval_required:
        decision = "pay_now"
        confidence = 0.9
        reasoning = "High urgency and policy-safe invoice justify immediate payment."
    else:
        decision = "schedule"
        confidence = 0.87 if amount <= 500 else 0.75
        reasoning = "Scheduling balances liquidity and due-date compliance."

    return AIMessage(
        content=json.dumps(
            {
                "decision": decision,
                "reasoning": reasoning,
                "confidence_score": confidence,
            }
        )
    )


def decision_agent(state: InvoiceState) -> InvoiceState:
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a finance AI. Return valid JSON with keys: decision, reasoning, confidence_score.",
            ),
            (
                "human",
                (
                    "Invoice amount: {amount}, urgency: {urgency_score}, risk: {risk_flag}, "
                    "approval_required: {approval_required}, payment_method: {payment_method}, "
                    "optimal_payment_date: {optimal_payment_date}."
                ),
            ),
        ]
    )

    payload = {
        "amount": state["invoice"]["amount"],
        "urgency_score": state["urgency_score"],
        "risk_flag": state["risk_flag"],
        "approval_required": state["approval_required"],
        "payment_method": state["payment_method"],
        "optimal_payment_date": state["optimal_payment_date"],
    }

    if os.getenv("OPENAI_API_KEY"):
        model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        chain = prompt | model | JsonOutputParser()
        result = chain.invoke(payload)
    else:
        chain = RunnableLambda(_mock_llm) | JsonOutputParser()
        result = chain.invoke(payload)

    return {
        **state,
        "decision": result["decision"],
        "reasoning": result["reasoning"],
        "confidence_score": float(result["confidence_score"]),
    }
