from pathlib import Path

from app.services.pdf_extractor import extract_pdf
from app.services.docx_extractor import extract_docx
from app.schemas.extraction_schema import ExtractedDocument


def extract_document(file_path: str) -> ExtractedDocument:

    file_path = Path(file_path)

    file_extension = file_path.suffix.lower()

    if file_extension == ".pdf":
        return extract_pdf(str(file_path))

    elif file_extension == ".docx":
        return extract_docx(str(file_path))

    else:
        raise ValueError(f"Unsupported file format: {file_extension}")
