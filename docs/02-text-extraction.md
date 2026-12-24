# Phase 2 – Text Extraction

## Objective
Extract document content and available metadata from uploaded PDF and DOCX files and represent the result using structured Pydantic models.

## Technologies
- PyMuPDF (`pymupdf`) – PDF extraction.
- `python-docx` – DOCX extraction.
- Pydantic – structured extraction schemas.

## Service structure
- `app/services/pdf_extractor.py`
- `app/services/docx_extractor.py`
- `app/services/text_extraction.py`

The dispatcher selects the appropriate extractor based on the document file type.

## PDF extraction
The PDF extractor uses PyMuPDF to:
- Open the PDF.
- Read document metadata where available.
- Read the total page count.
- Extract text page by page.
- Record page numbers and character counts.

PDF metadata may be missing. Scanned/image-only pages may produce little or no text because OCR has not yet been implemented.

## DOCX extraction
The DOCX extractor uses `python-docx` to extract:
- Paragraphs.
- Tables, including rows and cell values.

A reliable rendered page count is not available from `python-docx`, so `total_pages` is left as `None` for DOCX documents.

Paragraphs and tables are currently represented in separate collections. Their original interleaving in the DOCX document is therefore not preserved.

## Extraction schemas
Defined in `app/schemas/extraction_schema.py`:
- `DocumentMetadata`
- `PageContent`
- `ParagraphContent`
- `TableContent`
- `ExtractedDocument`

`DocumentMetadata` includes fields such as document UUID, filename, file type, file size, page count when available, common document metadata, upload time and extraction time.

## Output
An `ExtractedDocument` object containing metadata and either page-based PDF content or paragraph/table-based DOCX content.

## Verification performed
PDF and DOCX extraction were both tested successfully. Extracted metadata and content were inspected.

## Current scope and limitations
- OCR is deferred.
- DOCX page numbers are not provided.
- DOCX paragraph/table ordering is not yet unified into a single ordered stream.
- Some PDF metadata fields can legitimately be `None`.
