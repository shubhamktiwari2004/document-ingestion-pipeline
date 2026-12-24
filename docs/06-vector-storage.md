# Phase 6 – Vector Storage

## Objective
Persist each document chunk, its embedding and its metadata in a vector database so the content can be retrieved later.

## Technology
ChromaDB

## Configuration
The project uses ChromaDB's local persistent client.

Configured in `app/core/config.py`:
- `CHROMA_DB_DIR = BASE_DIR / "chroma_db"`

Collection:
- Name: `documentflow`
- Distance space: `cosine`

The collection is created or reused using `get_or_create_collection()`.

## Implementation
Storage logic is implemented in `app/services/vector_store.py`.

The service initializes:
- A `chromadb.PersistentClient` pointing to the configured directory.
- A collection named `documentflow`.

The `store_embeddings(chunks, embeddings)` function:
1. Checks that the number of chunks equals the number of embeddings.
2. Uses each chunk UUID as the ChromaDB record ID.
3. Stores the embedding vector.
4. Stores the original chunk text as the document.
5. Stores document and chunk references as metadata.
6. Returns the collection record count.

## Stored fields

| ChromaDB field | Value |
|---|---|
| `ids` | Chunk UUID |
| `embeddings` | 768-dimensional vector |
| `documents` | Chunk text |
| `metadatas` | Document and chunk metadata |

Metadata includes:
- `document_id`
- `chunk_index`
- `source_filename`
- `page_number`
- `paragraph_number`
- `table_number`

Unavailable page, paragraph or table references are currently represented as `0`, because ChromaDB metadata values must be supported scalar types.

## Persistence verification
After inserting two records, a separate `PersistentClient` was initialized and the `documentflow` collection was retrieved again.

Observed result:
```text
STORED RECORDS: 2
```

This verifies that the records can be read from the persistent collection after reconnecting.

## Important implementation note
`collection.add()` is an insert operation and expects IDs that are not already present. Reprocessing the same chunks requires an explicit duplicate/update strategy, such as `upsert()` or deleting the old records before inserting replacements. A document-level reprocessing policy has not yet been implemented.

## Output
A persistent ChromaDB collection containing chunk text, embeddings and metadata.

## Current limitations
- Local disk storage only.
- Duplicate handling and document deletion are not yet implemented.
- Retrieval/query operations have not yet been implemented.
