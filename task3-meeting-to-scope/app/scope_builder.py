from __future__ import annotations

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from feasibility import check_feature_feasibility
from transcript_processor import extract_requirements


def build_scope_from_transcript(transcript: str) -> dict:
    requirements = extract_requirements(transcript)
    feasibility = [
        {"requirement": req, "status": check_feature_feasibility(req)}
        for req in requirements
    ]

    return {
        "project_objective": "Improve customer search and buying experience on the website.",
        "deliverables": [
            "Search improvements",
            "Filter configuration",
            "Mobile usability review",
            "Project proposal readiness",
        ],
        "requirements": requirements,
        "feasibility": feasibility,
        "approval_required": True,
    }
