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


kb_module = load_module(
    "task1_knowledge_brain_app_knowledge_service",
    ROOT / "app" / "knowledge_service.py",
)
get_knowledge_answer = kb_module.get_knowledge_answer


def test_logo_answer_is_grounded():
    answer = get_knowledge_answer("How do I update my website logo?")
    assert answer["status"] == "answered"
    assert answer["needs_human"] is False
    assert len(answer["sources"]) > 0


def test_missing_answer_requires_human():
    answer = get_knowledge_answer("Why is my account frozen?")
    assert answer["status"] == "needs_human"
    assert answer["needs_human"] is True
