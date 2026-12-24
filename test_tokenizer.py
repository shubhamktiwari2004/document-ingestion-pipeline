from app.services.text_chunker import split_text_into_chunks
from app.utils.tokenizer import count_tokens, encode_text

text = "DocumentFlow is building a document ingestion pipeline. " * 200

chunks = split_text_into_chunks(text)

for index, chunk in enumerate(chunks, start=1):
    tokens = encode_text(chunk)

    print(f"\nCHUNK {index}")
    print("First 20 tokens:", tokens[:20])
    print("Last 50 tokens:", tokens[-50:])
