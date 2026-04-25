from __future__ import annotations

import logging
import random
from datetime import date, datetime, timedelta

logger = logging.getLogger(__name__)


def calculate_cashback(amount: float, card_rate: float = 0.02) -> float:
    cashback = round(amount * card_rate, 2)
    logger.info("cashback_calculated amount=%s cashback=%s", amount, cashback)
    return cashback


def get_cashflow_forecast(target_date: str) -> float:
    """
    Mock forecast function.
    Positive means enough projected liquidity.
    """
    parsed = datetime.strptime(target_date, "%Y-%m-%d").date()
    days = (parsed - date.today()).days
    forecast = 3000.0 - (max(0, 7 - days) * 250.0)
    logger.info("cashflow_forecast target_date=%s forecast=%s", target_date, forecast)
    return forecast


def compute_optimal_payment_date(due_date: str, early_discount_percent: float) -> str:
    due = datetime.strptime(due_date, "%Y-%m-%d").date()
    if early_discount_percent > 1.0:
        optimized = due - timedelta(days=5)
    else:
        optimized = due - timedelta(days=1)
    optimal_str = max(optimized, date.today()).isoformat()
    logger.info("optimal_payment_date due=%s optimal=%s", due_date, optimal_str)
    return optimal_str


def stripe_payment_api(invoice_id: int, amount: float, method: str) -> str:
    """
    Mock Stripe payment endpoint.
    Randomized transient failures emulate real network/API instability.
    """
    fail_chance = 0.2 if method == "card" else 0.1
    if random.random() < fail_chance:
        logger.warning("stripe_mock transient_failure invoice_id=%s", invoice_id)
        raise RuntimeError("Transient Stripe API error")
    logger.info("stripe_mock success invoice_id=%s method=%s amount=%s", invoice_id, method, amount)
    return "succeeded"
