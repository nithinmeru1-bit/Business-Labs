from __future__ import annotations

from typing import Any, Dict


def classify_email(email: Dict[str, str]) -> str:
    body = (email.get("body") or "").lower()
    subject = (email.get("subject") or "").lower()
    combined = f"{subject} {body}"

    if "logo" in combined or "how do i" in combined or "update" in combined:
        return "how_to"
    if "refund" in combined or "cancel" in combined:
        return "refund_cancellation"
    if "bug" in combined or "error" in combined or "issue" in combined:
        return "troubleshooting"
    if "quote" in combined or "pricing" in combined or "estimate" in combined:
        return "quote_request"
    if "project" in combined or "feature" in combined or "custom" in combined:
        return "project_request"
    if "complaint" in combined or "broken" in combined or "poor" in combined:
        return "complaint"
    return "follow_up"


def draft_reply(email: Dict[str, str], category: str, knowledge: Dict[str, Any]) -> Dict[str, Any]:
    summary = f"Customer asks about: {email.get('subject', 'support request')}"
    answer = knowledge.get("answer", "Please clarify the request.")
    evidence = knowledge.get("sources", [])
    risk = "low" if category in {"how_to", "follow_up"} else "medium"
    if category in {"refund_cancellation", "complaint", "quote_request"}:
        risk = "high"
    return {
        "category": category,
        "summary": summary,
        "reply": f"Thanks for reaching out. {answer}",
        "evidence": evidence,
        "risk": risk,
        "requires_human_approval": knowledge.get("needs_human", False) or risk == "high",
    }
