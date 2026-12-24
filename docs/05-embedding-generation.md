# Phase 5 – Embedding Generation

## Objective
Convert each text chunk into a numerical vector so that chunks can later be compared by semantic similarity.

## Technologies
- FastEmbed – local embedding inference.
- `BAAI/bge-base-en-v1.5` – selected embedding model.

## Model configuration
- Model: `BAAI/bge-base-en-v1.5`
- Vector dimensions: 768
- Inference: local
- API key: not required

The number of dimensions describes the length of each vector. A larger vector is not automatically better; model quality and suitability also matter.

## Implementation
Embedding generation is implemented in `app/services/embedding_service.py`.

The service:
1. Receives a list of `DocumentChunk` objects.
2. Extracts the text from each chunk.
3. Passes the texts to the FastEmbed model.
4. Generates one embedding for each text.
5. Converts each embedding array to a Python list of floating-point values.

## Input and output
- Input: `list[DocumentChunk]`
- Output: `list[list[float]]`

The expected relationship is one embedding per chunk, in the same order as the input chunks.

## Verification performed
The test pipeline ran extraction, cleaning, chunking and embedding generation.

Observed test output:
- Total chunks: 2
- Total embeddings: 2
- Vector dimensions: 768
- Embedding values: numeric floating-point values

## Important note for future query embedding
When implementing retrieval, query embedding must follow the embedding model's recommended query formatting/instructions. BGE models may use a query-specific instruction for search queries. This has not yet been added because query retrieval is outside the completed ingestion stage.

## Output
A 768-dimensional embedding vector for every generated document chunk.
