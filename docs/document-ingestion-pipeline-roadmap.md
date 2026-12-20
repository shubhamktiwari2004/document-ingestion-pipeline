# Document Ingestion Pipeline

## Project purpose

Build a standalone Python project that demonstrates how documents are
ingested, processed, converted into embeddings, and stored in a vector
database.

This project is a learning foundation for the ingestion component of
**KnowFlow AI**. The goal is to understand each stage and implement it
deliberately rather than relying on an end-to-end framework.

## Scope

### Supported document formats (initial version)

-   PDF (`.pdf`)
-   Microsoft Word (`.docx`)

### Included

-   Document upload and file validation
-   Text extraction
-   Document metadata and document records
-   Text chunking
-   Embedding generation
-   Vector storage in ChromaDB
-   Testing and documentation

### Not included initially

-   Frontend
-   Chat interface
-   LLM answer generation
-   Retrieval-augmented question answering
-   OCR for scanned PDFs
-   Background workers and distributed processing

These can be considered after the ingestion pipeline works end to end.

------------------------------------------------------------------------

## Architecture overview

The ingestion flow will be:

1.  User uploads a PDF or DOCX file.
2.  The application validates the file and stores the original.
3.  A document record is created with an ID and metadata.
4.  The appropriate extractor reads the file and returns text.
5.  Extracted text is split into smaller chunks.
6.  Each chunk is converted into an embedding vector.
7.  Chunks, vectors, and useful metadata are stored in ChromaDB.

**Important distinction:** The original file, the logical document
record, and the chunks are separate concepts. One document can produce
many chunks.

## Technology choices

  -----------------------------------------------------------------------
  Area                    Initial choice          Why
  ----------------------- ----------------------- -----------------------
  Language                Python                  Main implementation
                                                  language

  API                     FastAPI                 Upload endpoint and API
                                                  testing

  PDF extraction          PyMuPDF                 PDF text and page-level
                                                  extraction

  DOCX extraction         python-docx             Reading Word paragraphs
                                                  and tables

  Chunking                Custom Python code      Understand splitting
                                                  before using a
                                                  framework

  Embeddings              Sentence Transformers   Generate vectors
                                                  locally for the
                                                  learning project

  Vector database         ChromaDB                Store and search vector
                                                  records

  API testing             Swagger UI              Exercise endpoints
                                                  during development

  IDE                     PyCharm                 Development environment
  -----------------------------------------------------------------------

PostgreSQL may be added later for durable document records and
application metadata. It is not required for the first extraction
exercises.

------------------------------------------------------------------------

# Implementation roadmap

## Stage 1 --- Project foundation

**Goal:** Create a working, clean FastAPI project and understand the
basic structure.

Tasks: - Create a separate project and virtual environment. - Install
FastAPI and the initial document-processing dependencies. - Create the
application entry point. - Run the development server. - Open and test
the Swagger UI. - Add a `.gitignore` and initial README.

Deliverable: - A minimal FastAPI application that runs locally.

Status: **Current setup stage**

## Stage 2 --- Document formats and text extraction

**Goal:** Understand how PDF and DOCX files are read and how their text
is extracted.

Concepts: - What a PDF and DOCX file contain. - Difference between a
file and the text extracted from it. - Page-level PDF extraction. -
Paragraph and table extraction from DOCX. - Empty pages, formatting, and
extraction limitations. - Why scanned PDFs may require OCR.

Tasks: - Obtain sample PDF and DOCX files. - Write a small standalone
PDF extraction experiment using PyMuPDF. - Write a DOCX extraction
experiment using python-docx. - Inspect the output and test documents
with paragraphs and tables. - Define a common extraction result so later
stages do not depend on file format.

Deliverable: - Working PDF and DOCX extraction functions that return a
consistent text representation.

## Stage 3 --- Document records and file handling

**Goal:** Represent each uploaded file as a document in the application.

Concepts: - Original file versus document record. - Unique document
IDs. - Metadata and processing status. - File validation and safe
filenames. - Storage paths and duplicate uploads.

Tasks: - Create an upload endpoint. - Validate supported extensions and
file size. - Store the original file safely. - Create a document record
with fields such as document ID, filename, file type, upload time, and
status. - Connect the upload flow to the correct extractor.

Deliverable: - An uploaded file is stored and represented by a document
record.

## Stage 4 --- Text chunking

**Goal:** Split extracted document text into useful smaller pieces.

Concepts: - Why an entire document is not usually sent as one unit. -
Chunk size. - Chunk overlap. - Character-based versus token-based
splitting. - Paragraph and page boundaries. - Chunk IDs, indexes, and
source metadata.

Tasks: - Implement a basic character-based chunker. - Add configurable
chunk size and overlap. - Test short, long, empty, and uneven text. -
Preserve document ID and page/source information where available. -
Inspect chunk output manually.

Deliverable: - Each document can be transformed into an ordered
collection of chunks.

## Stage 5 --- Embedding generation

**Goal:** Understand and generate vector representations of chunks.

Concepts: - What embeddings represent. - How text becomes a numerical
vector. - Embedding dimensions. - Semantic similarity. - Why ingestion
and query embeddings must use compatible models.

Tasks: - Select and configure an embedding model. - Generate an
embedding for one chunk. - Inspect vector dimensions and data types. -
Generate embeddings for multiple chunks. - Handle model errors and empty
input.

Deliverable: - Every valid chunk has an embedding generated by the
chosen model.

## Stage 6 --- ChromaDB integration

**Goal:** Store and inspect chunk records and their vectors in ChromaDB.

Concepts: - Collections. - Record IDs. - Documents, embeddings, and
metadata. - Persistence. - Adding, retrieving, and deleting records. -
Avoiding duplicate IDs and stale records.

Tasks: - Create a persistent ChromaDB collection. - Store chunk text,
IDs, metadata, and embeddings. - Retrieve records to verify storage. -
Confirm data remains available after restarting the application. - Test
deleting a document's associated chunks.

Deliverable: - Processed document chunks and their embeddings are stored
persistently in ChromaDB.

## Stage 7 --- End-to-end ingestion API

**Goal:** Connect all previously tested stages into one ingestion
workflow.

Tasks: - Create a clear service for each responsibility. - Connect
upload, document creation, extraction, chunking, embedding, and vector
storage. - Track processing status and errors. - Return a useful
ingestion response, such as document ID, status, and chunk count. - Keep
API routes thin and processing logic in services.

Deliverable: - Uploading a PDF or DOCX triggers the complete ingestion
pipeline.

## Stage 8 --- Testing, reliability, and GitHub readiness

**Goal:** Make the project understandable, testable, and presentable.

Tasks: - Test each service independently. - Test successful PDF and DOCX
ingestion. - Test unsupported, empty, corrupt, and oversized files. -
Test duplicate uploads and cleanup behavior. - Add logging and clear
error handling. - Document setup, architecture, API usage, and design
decisions. - Add sample requests and test instructions to the README. -
Push the completed project to GitHub.

Deliverable: - A documented and testable standalone ingestion pipeline
repository.

------------------------------------------------------------------------

# Design principles for this project

1.  **Understand before abstracting:** Start with small experiments,
    then move code into reusable services.
2.  **Separate responsibilities:** File handling, extraction, chunking,
    embedding, and vector storage should be independently testable.
3.  **Keep formats out of downstream logic:** PDF and DOCX extractors
    should produce a common representation for chunking.
4.  **Preserve traceability:** Every chunk should be traceable to its
    source document and, where possible, its page.
5.  **Make important settings explicit:** Configure chunk size, overlap,
    model choice, storage location, and supported file types rather than
    hiding important behavior behind defaults.
6.  **Verify every stage:** Inspect outputs before connecting the next
    stage.
7.  **Avoid premature complexity:** Do not introduce orchestration
    frameworks, queues, OCR, or distributed services until the basic
    pipeline is understood and working.

# Current learning checkpoint

We have discussed the roles of the document-processing libraries:

-   **PyMuPDF:** Used to read PDF files and extract text and page
    information.
-   **python-docx:** Used to read and work with Microsoft Word `.docx`
    files.
-   **pypdf:** An alternative PDF library, useful for reading and
    manipulating PDFs.

Initial dependencies for the foundation and extraction exercises:

``` bash
pip install "fastapi[standard]"
pip install pymupdf
pip install python-docx
```

The embedding and ChromaDB dependencies will be installed when those
stages begin.

## Immediate next steps

1.  Create the project in PyCharm with its own virtual environment.
2.  Install the initial dependencies.
3.  Create and run a minimal FastAPI application.
4.  Move into Stage 2 and experiment with PDF and DOCX extraction
    separately.

## Completion criteria

The project is complete when a user can upload a PDF or DOCX, the
application creates a document record, extracts and chunks its text,
generates embeddings, and stores the resulting chunk records in
persistent ChromaDB storage. The project should include tests and
documentation explaining each stage.

------------------------------------------------------------------------

*This roadmap is a living document. Update the status, decisions, and
deliverables as implementation progresses.*
