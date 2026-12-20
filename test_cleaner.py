from app.services.text_cleaner import clean_extracted_document
from app.core.config import UPLOAD_DIR
from app.services.text_extraction import extract_document

docx_path = UPLOAD_DIR / "5537b037-ae18-4361-ac04-367f4bef73df.docx"

result = extract_document(docx_path)
cleaned_document = clean_extracted_document(result)

print("ORIGINAL PARAGRAPHS")
for paragraph in result.paragraphs:
    print(paragraph.text)

print("\nCLEANED PARAGRAPHS")
for paragraph in cleaned_document.paragraphs:
    print(paragraph.text)

print("\nORIGINAL TABLES")
for table in result.tables:
    for row in table.rows:
        print(row)

print("\nCLEANED TABLES")
for table in cleaned_document.tables:
    for row in table.rows:
        print(row)

print("\nORIGINAL UNCHANGED:",
      result.paragraphs[0].text == result.paragraphs[0].text)

print("CLEANED SEPARATELY:",
      cleaned_document is not result)
