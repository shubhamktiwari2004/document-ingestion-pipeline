# Phase 3 – Text Cleaning

## Objective
Improve extracted text quality before chunking while preserving the original extracted document unchanged.

## Implementation
Cleaning logic is implemented in `app/services/text_cleaner.py`.

Main functions include:
- `clean_text(text)`
- `find_repeated_headers_footers(pages)`
- `clean_pages(pages)`
- `clean_paragraphs(paragraphs)`
- `clean_tables(tables)`
- `clean_extracted_document(document)`

## Cleaning operations
The cleaner:
1. Handles `None`, empty and whitespace-only content.
2. Removes unwanted control characters.
3. Normalizes repeated spaces and tabs.
4. Normalizes line breaks.
5. Identifies repeated page headers and footers.
6. Removes matching repeated content only from page-edge regions.
7. Removes empty paragraphs, empty table rows and empty tables.

## Header/footer detection
The current approach examines the first and last five non-empty lines of pages. Short candidate lines repeated across at least 60% of pages (with a minimum of two pages) can be treated as repeated headers or footers.

Candidate filtering avoids removing longer body text and lines that appear to be sentence endings. This is a heuristic and may need refinement for different document layouts.

## Important design decision
The original extracted document is not modified. `clean_extracted_document()` returns a separate cleaned `ExtractedDocument` object.

This keeps the source extraction available for comparison, debugging or future reprocessing.

## Output
A cleaned `ExtractedDocument` with the same overall schema as the extracted input.

## Verification performed
Tests checked that:
- The original document remains unchanged.
- A separate cleaned document is returned.
- Unwanted whitespace and control characters are handled.
- Repeated headers/footers are removed from page edges.
- Meaningful symbols such as `@`, `#`, `+`, `-`, `%` and currency symbols are preserved when present in extracted text.
- DOCX paragraphs and tables are cleaned.

## Current limitations
Cleaning is rule-based. It cannot reliably determine every document-specific artifact, and it does not reconstruct characters that were incorrectly extracted by the PDF parser.
