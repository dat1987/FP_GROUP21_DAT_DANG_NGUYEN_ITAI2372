from __future__ import annotations

from dataclasses import dataclass


@dataclass
class MetricsTracker:
    cost_saved: float = 0.0
    payment_errors: int = 0
    approvals: int = 0
    automated: int = 0
    total: int = 0

    def as_dict(self) -> dict[str, float]:
        approval_rate = (self.approvals / self.total) if self.total else 0.0
        automation_rate = (self.automated / self.total) if self.total else 0.0
        return {
            "cost_saved": round(self.cost_saved, 2),
            "payment_errors": float(self.payment_errors),
            "approval_rate": round(approval_rate, 4),
            "automation_rate": round(automation_rate, 4),
        }
