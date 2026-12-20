import pymupdf
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
from app.schemas.extraction_schema import (
    DocumentMetadata,
    PageContent,
    ExtractedDocument
)

pages = []


def parse_pdf_date(pdf_date: str):
    if not pdf_date:
        return None

    pdf_date = pdf_date.replace("D:", "")

    try:
        return datetime.strptime(
            pdf_date,
            "%Y%m%d%H%M%S%z"
        )

    except ValueError:
        return None


def extract_pdf(file_path: str):
    file_path = Path(file_path)

    with pymupdf.open(file_path) as pdf_document:
        document_metadata = pdf_document.metadata

        # Document metadata
        metadata = DocumentMetadata(
            document_id=uuid4(),
            filename=file_path.name,
            file_type="pdf",
            file_size=file_path.stat().st_size,
            total_pages=pdf_document.page_count,
            title=document_metadata.get("title"),
            author=document_metadata.get("author"),
            subject=document_metadata.get("subject"),
            creator=document_metadata.get("creator"),
            producer=document_metadata.get("producer"),
            creation_date=parse_pdf_date(
                document_metadata.get("creationDate")
            ),
            modification_date=parse_pdf_date(
                document_metadata.get("modDate")
            ),
            uploaded_at=datetime.now(timezone.utc),
            extracted_at=datetime.now(timezone.utc)
        )

        # Page-wise text extraction
        pages = []

        for page_number, page in enumerate(pdf_document, start=1):
            page_text = page.get_text("text")

            page_info = PageContent(
                page_number=page_number,
                text=page_text,
                character_count=len(page_text)
            )

            pages.append(page_info)

        return ExtractedDocument(
            metadata=metadata,
            pages=pages
        )


