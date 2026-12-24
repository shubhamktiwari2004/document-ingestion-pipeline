# Phase 1 – Document Upload and Validation

## Objective
Accept PDF and DOCX documents through the FastAPI backend, validate them, and save valid files locally for further processing.

## Technologies
- FastAPI – exposes the upload endpoint.
- Python `pathlib` and `uuid` – file paths and unique stored filenames.
- Pydantic – validates the upload response schema.

## Endpoint
`POST /upload`

## Configuration
The application configuration includes:
- `UPLOAD_DIR`: project-level `uploads/` directory.
- `MAX_FILE_SIZE`: 10 MB (`10 * 1024 * 1024`).
- `ALLOWED_EXTENSIONS`: `.pdf` and `.docx`.

## Processing flow
1. Receive an uploaded file.
2. Check that its extension is allowed.
3. Check the file size against the configured limit.
4. Validate the actual file content rather than relying only on the filename extension.
5. Generate a UUID-based stored filename while retaining the original extension.
6. Save the file in `uploads/`.
7. Return an upload response containing the original filename, stored filename, file size and status/message.

## Output
A validated document saved under a unique filename in the local `uploads/` directory.

## Verification performed
- Valid PDF and DOCX uploads were tested.
- A renamed text file was considered in validation testing to ensure extension alone is not trusted.
- The 10 MB size limit was established for rejection of oversized uploads.

## Current scope and limitations
- Only PDF and DOCX are accepted.
- Files are stored locally.
- Uploaded files are excluded from Git using `.gitignore`; `uploads/.gitkeep` keeps the directory in the repository.
- Authentication, cloud object storage and asynchronous processing are not part of the current implementation.
