"""Compatibility entry point for the project scaffold.

The repository contains directories with hyphenated names, which are not valid Python
package identifiers. Import them through importlib so the API wrapper remains usable
without renaming the project folders.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_module(module_name: str, file_path: Path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module {module_name} from {file_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


kb_module = load_module(
    "task1_knowledge_brain_knowledge_service",
    ROOT / "task1-knowledge-brain" / "app" / "knowledge_service.py",
)
msg_module = load_module(
    "task2_inbox_agent_classifier",
    ROOT / "task2-inbox-agent" / "src" / "classifier.py",
)
scope_module = load_module(
    "task3_meeting_to_scope_scope_builder",
    ROOT / "task3-meeting-to-scope" / "app" / "scope_builder.py",
)

get_knowledge_answer = kb_module.get_knowledge_answer
classify_email = msg_module.classify_email
draft_reply = msg_module.draft_reply
build_scope_from_transcript = scope_module.build_scope_from_transcript


try:
    from fastapi import Body, FastAPI, HTTPException
    from fastapi.responses import FileResponse
    from fastapi.staticfiles import StaticFiles
except ImportError:  # pragma: no cover - optional dependency for the app entry point
    Body = None
    FastAPI = None
    HTTPException = None
    FileResponse = None
    StaticFiles = None


FRONTEND_DIR = ROOT / "frontend"


if FastAPI is not None:
    app = FastAPI(title="AI Tech Consultant API")
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/")
    def root():
        return FileResponse(FRONTEND_DIR / "index.html")

    @app.get("/favicon.ico")
    def favicon():
        return FileResponse(FRONTEND_DIR / "favicon.svg", media_type="image/svg+xml")

    @app.post("/knowledge")
    def knowledge(payload: dict = Body(...)):
        question = payload.get("question") if isinstance(payload, dict) else None
        if not isinstance(question, str) or not question.strip():
            raise HTTPException(status_code=400, detail="Question is required.")
        return get_knowledge_answer(question.strip())

    @app.post("/classify")
    def classify(payload: dict = Body(...)):
        email = payload.get("email") if isinstance(payload, dict) and "email" in payload else payload
        if not isinstance(email, dict):
            raise HTTPException(status_code=400, detail="Email payload is required.")
        category = classify_email(email)
        draft = draft_reply(email, category, {"answer": "Sample answer", "needs_human": False, "sources": []})
        return {"category": category, "draft": draft}

    @app.post("/scope")
    def scope(payload: dict = Body(...)):
        transcript = payload.get("transcript") if isinstance(payload, dict) and "transcript" in payload else payload
        if not isinstance(transcript, str) or not transcript.strip():
            raise HTTPException(status_code=400, detail="Transcript is required.")
        return build_scope_from_transcript(transcript.strip())


def main() -> None:
    print("AI Tech Consultant demo")
    print("=" * 30)
    answer = get_knowledge_answer("How do I update my website logo?")
    print(answer["answer"])
    email = {
        "from": "client@example.com",
        "subject": "How do I update my logo?",
        "body": "Hi, how do I update my website logo in the admin area? Please let me know.",
    }
    category = classify_email(email)
    print(category)
    transcript = "The client wants improved search, filters, and a better mobile experience."
    print(build_scope_from_transcript(transcript)["project_objective"])


if __name__ == "__main__":
    main()
