"""Small demo runner for the AI Tech Consultant project scaffold."""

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
    "task1_knowledge_brain_app_knowledge_service",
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


def main() -> None:
    print("AI Tech Consultant demo")
    print("=" * 30)

    kb_answer = get_knowledge_answer("How do I update my website logo?")
    print("Task 1 - Knowledge Brain:")
    print(f"  Answer: {kb_answer['answer']}")
    print(f"  Confidence: {kb_answer['confidence']}")
    print(f"  Sources: {len(kb_answer['sources'])}")

    email = {
        "from": "client@example.com",
        "subject": "How do I update my logo?",
        "body": "Hi, how do I update my website logo in the admin area? Please let me know.",
    }
    category = classify_email(email)
    draft = draft_reply(email, category, kb_answer)
    print("\nTask 2 - Inbox Agent:")
    print(f"  Category: {category}")
    print(f"  Draft: {draft['reply'][:100]}...")

    transcript = "A client wants improved search, filters, and a better mobile experience. They want customers to find products more quickly and perhaps add AI-based search later."
    scope = build_scope_from_transcript(transcript)
    print("\nTask 3 - Meeting to Scope:")
    print(f"  Objective: {scope['project_objective']}")
    print(f"  Deliverables: {len(scope['deliverables'])}")


if __name__ == "__main__":
    main()
