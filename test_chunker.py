from app.services.text_extraction import extract_document
from app.services.text_cleaner import clean_extracted_document
from app.services.text_chunker import chunk_document

file_path = "uploads/249a9097-ebe1-42c2-9b17-842b72493d44.pdf"

# Extract
document = extract_document(file_path)

# Clean
cleaned_document = clean_extracted_document(document)

# Chunk
chunks = chunk_document(cleaned_document)

print("\nTOTAL CHUNKS:", len(chunks))

for chunk in chunks:

    print("\n------------------------------")
    print("CHUNK ID:", chunk.chunk_id)
    print("CHUNK INDEX:", chunk.chunk_index)
    print("SOURCE FILE:", chunk.source_filename)
    print("PAGE:", chunk.page_number)
    print("PARAGRAPH:", chunk.paragraph_number)
    print("TABLE:", chunk.table_number)
    print("TEXT:", chunk.text)
