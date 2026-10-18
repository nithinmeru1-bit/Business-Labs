import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(module_name: str, file_path: Path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module {module_name} from {file_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


scope_module = load_module(
    "task3_meeting_to_scope_scope_builder",
    ROOT / "app" / "scope_builder.py",
)
build_scope_from_transcript = scope_module.build_scope_from_transcript


def test_scope_collects_requirements():
    transcript = "The client wants improved search, filters, and better mobile experience."
    scope = build_scope_from_transcript(transcript)
    assert scope["approval_required"] is True
    assert len(scope["requirements"]) > 0


def test_scope_has_feasibility_section():
    transcript = "The client wants AI-based search and a better mobile experience."
    scope = build_scope_from_transcript(transcript)
    assert len(scope["feasibility"]) > 0
