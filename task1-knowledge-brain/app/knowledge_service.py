"""Simple Knowledge Brain implementation used as a project scaffold."""

from __future__ import annotations

ARTICLE_LIBRARY = {
    "logo": {
        "title": "Updating your website logo",
        "url": "https://support.example.com/articles/update-logo",
    },
    "payment": {
        "title": "Payment settings and refund policies",
        "url": "https://support.example.com/articles/payment-settings",
    },
    "search": {
        "title": "Search filters and indexing",
        "url": "https://support.example.com/articles/search-filters",
    },
}


def get_knowledge_answer(question: str) -> dict:
    q = question.lower()
    if "logo" in q:
        return {
            "answer": "You can update your website logo from the branding settings page in the admin dashboard. Open Settings > Branding, upload the new logo, and save the change.",
            "status": "answered",
            "confidence": 0.91,
            "sources": [
                {"title": ARTICLE_LIBRARY["logo"]["title"], "url": ARTICLE_LIBRARY["logo"]["url"], "relevance": 0.95},
            ],
            "needs_human": False,
        }
    if "refund" in q or "cancel" in q:
        return {
            "answer": "Refund eligibility depends on the current account plan and the policy window. Check the billing policy page and confirm the refund request with the support team before making a commitment.",
            "status": "answered",
            "confidence": 0.83,
            "sources": [
                {"title": ARTICLE_LIBRARY["payment"]["title"], "url": ARTICLE_LIBRARY["payment"]["url"], "relevance": 0.89},
            ],
            "needs_human": True,
        }
    if "search" in q and "filter" in q:
        return {
            "answer": "Search filters are managed through product search configuration. If the requirement is not available through current settings, the system should treat it as a custom development requirement and clearly flag the limitation.",
            "status": "answered",
            "confidence": 0.8,
            "sources": [
                {"title": ARTICLE_LIBRARY["search"]["title"], "url": ARTICLE_LIBRARY["search"]["url"], "relevance": 0.86},
            ],
            "needs_human": False,
        }
    return {
        "answer": "The available knowledge base does not provide enough evidence to answer this question safely. Please escalate to a human expert or request more context.",
        "status": "needs_human",
        "confidence": 0.24,
        "sources": [],
        "needs_human": True,
    }
