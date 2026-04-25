from __future__ import annotations

from main import run_example


def test_run_example_contract() -> None:
    result = run_example()
    assert result["decision"] in {"pay_now", "schedule", "delay"}
    assert isinstance(result["confidence"], float)
    assert result["payment_method"] in {"card", "ach", "wire"}
