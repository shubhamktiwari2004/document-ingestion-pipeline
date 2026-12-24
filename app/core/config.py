from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

UPLOAD_DIR = BASE_DIR / "uploads"

MAX_FILE_SIZE = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = [".pdf", ".docx"]

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


CHROMA_DB_DIR = BASE_DIR / "chroma_db"
