from docx import Document
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4

from app.schemas.extraction_schema import (
    DocumentMetadata,
    ParagraphContent,
    TableContent,
    ExtractedDocument
)

def extract_docx(file_path: str):

    file_path = Path(file_path)

    docx_document = Document(file_path)

    core_properties = docx_document.core_properties

    # Document metadata
    metadata = DocumentMetadata(
            document_id=uuid4(),
            filename=file_path.name,
            file_type="docx",
            file_size=file_path.stat().st_size,
            total_pages=None,
            title=core_properties.title,
            author=core_properties.author,
            subject=core_properties.subject,
            creator=core_properties.author,
            creation_date=core_properties.created,
            modification_date=core_properties.modified,
            uploaded_at=datetime.now(timezone.utc),
            extracted_at=datetime.now(timezone.utc)
        )

    # Extract paragraphs
    paragraphs = []

    for paragraph_index, paragraph in enumerate(
        docx_document.paragraphs,
        start=1
    ):

        paragraph_text = paragraph.text.strip()

        if paragraph_text:

            paragraphs.append(
                ParagraphContent(
                    paragraph_number=paragraph_index,
                    text=paragraph_text,
                    character_count=len(paragraph_text)
                )
            )

    # Extract tables
    tables = []

    for table_index, table in enumerate(
        docx_document.tables,
        start=1
    ):

        table_data = []

        for row in table.rows:

            row_data = []

            for cell in row.cells:
                row_data.append(cell.text.strip())

            table_data.append(row_data)

        tables.append(
            TableContent(
                table_number=table_index,
                rows=table_data
            )
        )

    return ExtractedDocument(
            metadata=metadata,
            paragraphs=paragraphs,
            tables=tables
        )
