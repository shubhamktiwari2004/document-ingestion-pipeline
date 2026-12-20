from uuid import uuid4

from fastapi import UploadFile

from app.core.config import UPLOAD_DIR, MAX_FILE_SIZE


async def save_uploaded_file(file: UploadFile):

    extension = file.filename.split(".")[-1].lower()

    unique_filename = f"{uuid4()}.{extension}"

    file_path = UPLOAD_DIR / unique_filename

    file_size = 0

    with open(file_path, "wb") as uploaded_file:

        chunk = await file.read(1024 * 1024)

        while chunk:

            file_size += len(chunk)

            if file_size > MAX_FILE_SIZE:
                file_path.unlink(missing_ok=True)

                raise ValueError("File exceeds the maximum allowed size.")

            uploaded_file.write(chunk)

            chunk = await file.read(1024 * 1024)

    return {
        "stored_filename": unique_filename,
        "file_size": file_size,
        "file_path": file_path
    }
