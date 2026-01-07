from pathlib import Path

BASE_DIR = Path(".")

folders = [
    BASE_DIR / "backend" / "llm",
    BASE_DIR / "backend" / "rag",
    BASE_DIR / "backend" / "stt",
    BASE_DIR / "backend" / "tts",
    BASE_DIR / "frontend",
]

files = [
    BASE_DIR / "backend" / "app.py",
    BASE_DIR / "backend" / "config.py",
    BASE_DIR / "backend" / "requirements.txt",
    BASE_DIR / "backend" / "llm" / "gemini_client.py",
    BASE_DIR / "frontend" / "index.html",
    BASE_DIR / "frontend" / "styles.css",
    BASE_DIR / "frontend" / "app.js",
]

# Create folders
for folder in folders:
    folder.mkdir(parents=True, exist_ok=True)

# Create empty files
for file in files:
    file.touch(exist_ok=True)

print("✅ Project structure created successfully")