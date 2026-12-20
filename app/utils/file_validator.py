import zipfile
from pathlib import Path
from fastapi import HTTPException, UploadFile
from app.core.config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE


def validate_file_extension(file: UploadFile):

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Invalid document. Only PDF and DOCX files are supported."
        )


def validate_file_size(file: UploadFile):

    if file.size is not None and file.size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File too large. Maximum allowed size is 10 MB."
        )


async def validate_file_content(file: UploadFile):

    extension = Path(file.filename).suffix.lower()

    if extension == ".pdf":

        file_header = await file.read(5)

        await file.seek(0)

        if file_header != b"%PDF-":
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file content."
            )

    elif extension == ".docx":

        try:
            with zipfile.ZipFile(file.file) as docx_file:

                required_files = {
                    "[Content_Types].xml",
                    "word/document.xml"
                }

                if not required_files.issubset(docx_file.namelist()):
                    raise HTTPException(
                        status_code=400,
                        detail="Invalid DOCX file content."
                    )

        except zipfile.BadZipFile:
            raise HTTPException(
                status_code=400,
                detail="Invalid DOCX file content."
            )

        finally:
            await file.seek(0)
