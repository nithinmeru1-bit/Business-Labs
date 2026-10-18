from __future__ import annotations

from typing import List


def extract_requirements(transcript: str) -> List[str]:
    text = transcript.lower()
    requirements = []
    for phrase in [
        "improved search",
        "filters",
        "mobile experience",
        "ai-based search",
        "checkout changes",
        "order notifications",
        "payment integration",
    ]:
        if phrase in text:
            requirements.append(phrase)
    return requirements or ["unclear requirement"]
