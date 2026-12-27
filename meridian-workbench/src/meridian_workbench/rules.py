"""Deterministic attention rules. Python decides this, never the model."""

from datetime import date
from meridian_workbench.domain import (
    AttentionDecision,
    SupportCase,
    AttentionReason,
    OrderStatus
)

CLOSED_STATUSES = {"DELIVERED", "CANCELLED"}

def days_overdue(promised_date: date, as_of: date) -> int:
    """Whole days between the promised date and the batch date."""
    ##promised = date.fromisoformat(promised_date_text) -> Not needed anymore since type is already date
    return (as_of - promised_date).days
 
 
def needs_attention(case: SupportCase, as_of: date) -> AttentionDecision:
    """Return (flag, reason). Python decides this, never the model."""
    if case.order_status in CLOSED_STATUSES:
        return AttentionDecision(
            case.case_id,
            False,
            AttentionReason.CLOSED,
            0
        )
    days = days_overdue(case.promised_date, as_of)
    if days > 0:
        return AttentionDecision(
                    case.case_id,
                    True,
                    AttentionReason.OVERDUE_NOT_CLOSED,
                    days
                )
    return AttentionDecision(
                    case.case_id,
                    False,
                    AttentionReason.ON_TIME,
                    0
                )