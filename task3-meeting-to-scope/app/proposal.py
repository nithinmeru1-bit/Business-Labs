from __future__ import annotations


def prepare_proposal(scope: dict) -> dict:
    return {
        "executive_summary": "This project improves the customer journey by refining search and filters, then validating results against the client goals.",
        "deliverables": scope["deliverables"],
        "approval_required": True,
        "risk_notes": ["Unknown commercial constraints", "Unconfirmed acceptance criteria"],
    }
