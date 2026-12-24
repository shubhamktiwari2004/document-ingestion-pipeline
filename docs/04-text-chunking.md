# Phase 4 – Text Chunking

## Objective
Split cleaned document content into smaller text sections that can be embedded and retrieved independently.

## Implementation
- `app/services/text_chunker.py`
- `app/utils/tokenizer.py`
- `app/schemas/chunk_schema.py`

## Tokenizer
The project uses `tiktoken` with the `cl100k_base` encoding.

Tokenizer helper functions:
- `encode_text(text)`
- `decode_tokens(tokens)`
- `count_tokens(text)`

This is the selected tokenizer for the current implementation. It is not guaranteed to match the internal tokenizer of every future embedding model.

## Chunk configuration
Configured in `app/core/config.py`:
- `CHUNK_SIZE = 500`
- `CHUNK_OVERLAP = 50`

The splitter advances by 450 tokens each iteration, so adjacent full-size windows share 50 tokens.

## Processing flow
1. Convert the cleaned document into common text units.
2. PDF pages become page-level text units.
3. DOCX paragraphs and tables become text units.
4. Table cells are joined with ` | ` and table rows are separated by newlines.
5. Tokenize each text unit.
6. Split long units into windows of up to 500 tokens with 50-token overlap.
7. Create a `DocumentChunk` for each resulting piece.
8. Preserve source references such as page, paragraph or table number.

## Chunk schema
`DocumentChunk` contains:
- `chunk_id`: unique UUID.
- `document_id`: source document UUID.
- `chunk_index`: sequential index.
- `text`: chunk text.
- `source_filename`: source filename.
- `page_number`: optional page reference.
- `paragraph_number`: optional paragraph reference.
- `table_number`: optional table reference.

## Output
A list of `DocumentChunk` objects.

## Verification performed
- Tokenizer encode/decode and token counting were tested.
- Long text was split into multiple chunks.
- The configured overlap was checked using token windows.
- PDF and DOCX content was chunked.
- Chunk indexes and UUIDs were checked.
- Source metadata was retained.

## Current limitations and possible improvements
- Token boundaries can split a word.
- DOCX paragraphs and tables are stored separately during extraction, so their original interleaving is not retained.
- Related short paragraphs may become separate chunks, even when they form one semantic section.
- Boundary-aware splitting and semantic grouping can be considered later; the current implementation keeps the logic straightforward.
