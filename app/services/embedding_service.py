from fastembed import TextEmbedding
from app.schemas.chunk_schema import DocumentChunk

model = TextEmbedding(
    model_name="BAAI/bge-base-en-v1.5"
)


def generate_embeddings(chunks: list[DocumentChunk]) -> list[list[float]]:

    texts = [chunk.text for chunk in chunks]

    embeddings = model.embed(texts)

    return [
        embedding.tolist()
        for embedding in embeddings
    ]
