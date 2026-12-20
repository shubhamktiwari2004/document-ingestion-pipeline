import re
import unicodedata
from collections import Counter
from math import ceil

from app.schemas.extraction_schema import ExtractedDocument


def clean_text(text: str | None) -> str:
    """
    Clean individual text content.
    """

    # Handle None and empty values
    if not text:
        return ""

    cleaned_text = ""

    # Remove unwanted control characters
    for char in text:

        category = unicodedata.category(char)

        if category == "Cc" and char not in ("\n", "\t"):
            continue

        cleaned_text += char

    # Normalize spaces and tabs
    cleaned_text = re.sub(r"[ \t]+", " ", cleaned_text)

    # Normalize excessive line breaks
    cleaned_text = re.sub(r"\n{3,}", "\n\n", cleaned_text)

    # Remove leading and trailing whitespace
    return cleaned_text.strip()


def is_header_footer_candidate(line: str) -> bool:

    # Ignore long lines
    if len(line) > 60:
        return False

    # Ignore lines that look like normal sentences
    if line.endswith((".", "!", "?", ";")):
        return False

    return True


def find_repeated_headers_footers(pages):
    """
    Identify recurring lines near the beginning
    or end of PDF pages.
    """

    if len(pages) < 2:
        return set()

    candidates = []

    for page in pages:
        lines = [
            line.strip()
            for line in page.text.splitlines()
            if line.strip()
        ]

        edge_lines = lines[:5] + lines[-5:]

        candidates.extend(
            line
            for line in edge_lines
            if is_header_footer_candidate(line)
        )
    frequency = Counter(candidates)

    # Require recurrence across at least 60% of pages
    threshold = max(2, ceil(len(pages) * 0.6))

    repeated_lines = {
        line
        for line, count in frequency.items()
        if count >= threshold
    }

    return repeated_lines


def clean_pages(pages):
    """
    Clean PDF pages and remove recurring headers/footers.
    """

    repeated_lines = find_repeated_headers_footers(pages)

    cleaned_pages = []

    for page in pages:

        lines = page.text.splitlines()

        # Remove identified recurring header/footer lines
        filtered_lines = [
            line
            for line in lines
            if line.strip() not in repeated_lines
            and not re.fullmatch(
                r"Page\s+\d+(?:\s+of\s+\d+)?",
                line.strip(),
                re.IGNORECASE
            )
        ]

        cleaned_text = clean_text("\n".join(filtered_lines))

        # Skip pages with no meaningful content
        if not cleaned_text:
            continue

        cleaned_pages.append(
            page.model_copy(
                update={
                    "text": cleaned_text,
                    "character_count": len(cleaned_text)
                }
            )
        )

    return cleaned_pages


def clean_paragraphs(paragraphs):
    """
    Clean DOCX paragraphs and remove empty paragraphs.
    """

    cleaned_paragraphs = []

    for paragraph in paragraphs:

        cleaned_text = clean_text(paragraph.text)

        if not cleaned_text:
            continue

        cleaned_paragraphs.append(
            paragraph.model_copy(
                update={
                    "text": cleaned_text,
                    "character_count": len(cleaned_text)
                }
            )
        )

    return cleaned_paragraphs


def clean_tables(tables):
    """
    Clean DOCX table cells and remove completely empty rows.
    """

    cleaned_tables = []

    for table in tables:

        cleaned_rows = []

        for row in table.rows:

            cleaned_row = [
                clean_text(cell)
                for cell in row
            ]

            # Remove completely empty rows
            if not any(cleaned_row):
                continue

            cleaned_rows.append(cleaned_row)

        # Skip completely empty tables
        if not cleaned_rows:
            continue

        cleaned_tables.append(
            table.model_copy(
                update={
                    "rows": cleaned_rows
                }
            )
        )

    return cleaned_tables


def clean_extracted_document(document: ExtractedDocument):
    """
    Main cleaning function.
    Handles both PDF and DOCX extracted documents.
    """

    cleaned_pages = clean_pages(document.pages)

    cleaned_paragraphs = clean_paragraphs(
        document.paragraphs
    )

    cleaned_tables = clean_tables(
        document.tables
    )

    return document.model_copy(
        update={
            "pages": cleaned_pages,
            "paragraphs": cleaned_paragraphs,
            "tables": cleaned_tables
        }
    )
