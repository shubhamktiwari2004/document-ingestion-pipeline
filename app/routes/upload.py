from fastapi import APIRouter, UploadFile, File, HTTPException

from app.schemas.extraction_schema import ExtractedDocument
from app.services.text_extraction import extract_document
from app.utils.file_validator import (
    validate_file_extension,
    validate_file_size,
    validate_file_content
)

from app.services.file_service import save_uploaded_file


router = APIRouter()


@router.post("/upload", response_model=ExtractedDocument)
async def upload_document(file: UploadFile = File(...)):

    # Step 1: Validate extension
    validate_file_extension(file)

    # Step 2: Validate file size
    validate_file_size(file)

    # Step 3: Validate actual file content
    await validate_file_content(file)

    # Step 4: Save the document
    try:
        result = await save_uploaded_file(file)

    except ValueError as error:
        raise HTTPException(
            status_code=413,
            detail=str(error)
        )

    try:
        extracted_document = extract_document(result["file_path"])

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document extraction failed: {str(error)}"
        )

    return extracted_document
