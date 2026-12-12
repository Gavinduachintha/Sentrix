from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
PROMPT_PATH = BASE_DIR / "prompts"/ "sentrix.md"

def load_system_prompt():
    return PROMPT_PATH.read_text(encoding="utf-8")