from app.services.pdf_extractor import extract_pdf
from app.services.docx_extractor import extract_docx
from app.core.config import UPLOAD_DIR


pdf_path = UPLOAD_DIR / "5754c13f-3ddd-4452-9b22-7566981e6e83.docx"

result = extract_docx(str(pdf_path))

print(result)
