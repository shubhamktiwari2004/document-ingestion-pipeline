
from app.services.text_extraction import extract_document
from app.services.text_cleaner import clean_extracted_document
from app.services.text_chunker import chunk_document
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_embeddings

file_path = "uploads/249a9097-ebe1-42c2-9b17-842b72493d44.pdf"

# Extraction
document = extract_document(file_path)

# Cleaning
cleaned_document = clean_extracted_document(document)

# Chunking
chunks = chunk_document(cleaned_document)

# Embedding generation
embeddings = generate_embeddings(chunks)

total_records = store_embeddings(chunks, embeddings)


print("TOTAL CHUNKS:", len(chunks))
print("TOTAL EMBEDDINGS:", len(embeddings))
print("TOTAL RECORDS STORED:", total_records)

if embeddings:
    print("VECTOR DIMENSIONS:", len(embeddings[0]))
    print("FIRST 5 VALUES:", embeddings[0][:5])
