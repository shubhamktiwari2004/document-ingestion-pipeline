from app.schemas.extraction_schema import ExtractedDocument
from app.schemas.chunk_schema import DocumentChunk
from app.core.config import CHUNK_SIZE, CHUNK_OVERLAP
from app.utils.tokenizer import encode_text, decode_tokens


def chunk_document(document: ExtractedDocument) -> list[DocumentChunk]:

    chunks = []
    text_units = extract_text_units(document)

    chunk_index = 0

    for unit in text_units:

        text = unit["text"]

        if not text or not text.strip():
            continue

        text_chunks = split_text_into_chunks(text)

        for chunk_text in text_chunks:

            chunk = DocumentChunk(
                document_id=document.metadata.document_id,
                chunk_index=chunk_index,
                text=chunk_text,
                source_filename=document.metadata.filename,
                page_number=unit["page_number"],
                paragraph_number=unit["paragraph_number"],
                table_number=unit["table_number"]
            )

            chunks.append(chunk)
            chunk_index += 1

    return chunks


def extract_text_units(document: ExtractedDocument):

    text_units = []

    # PDF pages
    for page in document.pages:

        text_units.append({
            "text": page.text,
            "page_number": page.page_number,
            "paragraph_number": None,
            "table_number": None
        })

    # DOCX paragraphs
    for paragraph in document.paragraphs:

        text_units.append({
            "text": paragraph.text,
            "page_number": None,
            "paragraph_number": paragraph.paragraph_number,
            "table_number": None
        })

    # DOCX tables
    for table in document.tables:

        table_text = []

        for row in table.rows:
            row_text = " | ".join(row)
            table_text.append(row_text)

        text_units.append({
            "text": "\n".join(table_text),
            "page_number": None,
            "paragraph_number": None,
            "table_number": table.table_number
        })

    return text_units


def split_text_into_chunks(text: str) -> list[str]:

    tokens = encode_text(text)

    chunks = []
    start = 0

    while start < len(tokens):

        end = start + CHUNK_SIZE

        chunk_tokens = tokens[start:end]

        chunk_text = decode_tokens(chunk_tokens)

        if chunk_text.strip():
            chunks.append(chunk_text)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks
