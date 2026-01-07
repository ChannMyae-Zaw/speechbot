from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]  # backend/
DATA_DIR = BASE_DIR / "data"

def load_documents(filename: str) -> list[str]:
    file_path = DATA_DIR / filename
    text = file_path.read_text(encoding="utf-8")
    return [text]
