# Future Phase – Retrieval and RAG Implementation

## Current status
This phase is planned and has **not yet been implemented**.

The current project completes document ingestion: it accepts documents, extracts and cleans text, chunks content, generates embeddings and stores records in ChromaDB.

The next stage is to retrieve relevant chunks in response to a user's question and use them as context for an LLM.

## Planned retrieval flow
1. Accept a user's question.
2. Apply the embedding model's recommended query formatting.
3. Generate an embedding for the question using the same embedding model.
4. Query the `documentflow` ChromaDB collection.
5. Retrieve the most relevant chunks using vector similarity.
6. Optionally apply metadata filters or a relevance threshold.
7. Return the retrieved text and source metadata.

## Planned RAG generation flow
1. Receive the user's question.
2. Retrieve relevant document chunks.
3. Build a prompt containing the question and retrieved context.
4. Send the prompt and context to an LLM.
5. Return an answer grounded in the retrieved content.
6. Include source information where possible.

## Other future enhancements
- Pipeline orchestration: connect all ingestion services into one clean workflow.
- OCR: extract text from scanned PDFs and image-based documents.
- Improved chunking: preserve related paragraphs and the original order of DOCX paragraphs and tables.
- Document management: support deletion, reprocessing and duplicate handling.
- Retrieval evaluation: test relevance and tune retrieval settings.
- Production readiness: consider background jobs, logging, error handling, access control and scalable storage.

## Important distinction
**Ingestion** prepares and stores searchable document content.

**Retrieval** finds relevant stored content for a query.

**Generation** uses retrieved content to produce a natural-language answer with an LLM.

Together, retrieval and generation over the ingested documents form the RAG workflow.
