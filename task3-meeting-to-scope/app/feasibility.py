from __future__ import annotations


def check_feature_feasibility(requirement: str) -> str:
    requirement_lower = requirement.lower()
    if "ai" in requirement_lower or "custom" in requirement_lower:
        return "potential_custom_development"
    if "filter" in requirement_lower or "search" in requirement_lower:
        return "existing_configuration"
    if "payment" in requirement_lower:
        return "existing_feature_with_limitation"
    return "needs_clarification"
