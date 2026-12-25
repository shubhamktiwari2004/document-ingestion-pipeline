# DocumentFlow 🚀

### From documents to searchable knowledge.

A modular, backend-first document ingestion pipeline built with **Python, FastAPI, FastEmbed and ChromaDB** — designed as the foundation for a Retrieval-Augmented Generation (RAG) application.

---

## ⚡ What is DocumentFlow?

DocumentFlow transforms ordinary documents into **searchable vector representations**.

<blockquote>
📄 Upload → Extract → Clean → Chunk → Embed → Store
</blockquote>

The result? Documents prepared for semantic search and future AI-powered question answering.

![DocumentFlow Architecture](docs/images/shubhamktiwari2004-document-ingestion-pipeline-diagram.png)

<details>
<summary><strong>💡 Why are we building this?</strong></summary>

Traditional keyword search looks for matching words.

Semantic search looks for meaning.

For example:

| Document says | User asks |
|---|---|
| Annual compensation revision | When can an employee get a salary increase? |

These sentences use different words but express related concepts.

DocumentFlow prepares document content for semantic retrieval by converting text into numerical embeddings.

</details>

---

## 🏗️ System Architecture

The architecture of DocumentFlow, showing its application layers,
processing components, supporting technologies and storage.


<p align="center">
  <img
    src="docs/images/DocumentFlow Architecture Infographic.png"
    alt="DocumentFlow System Architecture"
    width="100%"
  />
</p>
## 🔄 How Data Flows Through DocumentFlow

Let's follow one document through the processing stages.

```mermaid
flowchart TD
    A["📄 sample.pdf"] --> B["Extract page text"]
    B --> C["Clean extracted text"]
    C --> D["Create text units"]
    D --> E["Tokenize and split"]

    E --> F["Chunk 1"]
    E --> G["Chunk 2"]

    F --> H["BGE Embedding"]
    G --> I["BGE Embedding"]

    H --> J["768-dimensional vector"]
    I --> K["768-dimensional vector"]

    J --> L["Store chunk + vector + metadata"]
    K --> M["Store chunk + vector + metadata"]

    L --> N[("ChromaDB")]
    M --> N

    style A fill:#2563eb,color:#fff
    style N fill:#15803d,color:#fff
```

### What exactly gets stored?

Each chunk becomes an individual record in ChromaDB.

| Component | Stored data |
|---|---|
| ID | Unique chunk UUID |
| Document | Actual chunk text |
| Embedding | 768 numerical values |
| Metadata | Document ID, filename, chunk index and source references |

Example of the logical structure:

```text
DocumentChunk
│
├── Chunk 1
│   ├── Chunk ID
│   ├── Text
│   ├── Embedding [768 dimensions]
│   └── Metadata
│
└── Chunk 2
    ├── Chunk ID
    ├── Text
    ├── Embedding [768 dimensions]
    └── Metadata
```

---

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| FastAPI | REST API |
| Pydantic | Data validation and schemas |
| PyMuPDF | PDF extraction |
| python-docx | DOCX extraction |
| tiktoken | Tokenization |
| FastEmbed | Embedding generation |
| BGE Base v1.5 | Embedding model |
| ChromaDB | Vector database |

---

## 📁 Project Structure

```text
DocumentFlow/
│
├── app/
│   ├── core/
│   │   └── config.py
│   │
│   ├── routes/
│   │   └── upload.py
│   │
│   ├── services/
│   │   ├── file_service.py
│   │   ├── pdf_extractor.py
│   │   ├── docx_extractor.py
│   │   ├── text_extraction.py
│   │   ├── text_cleaner.py
│   │   ├── text_chunker.py
│   │   ├── embedding_service.py
│   │   └── vector_store.py
│   │
│   ├── schemas/
│   │   ├── upload_schema.py
│   │   ├── extraction_schema.py
│   │   └── chunk_schema.py
│   │
│   ├── utils/
│   │   └── tokenizer.py
│   │
│   └── main.py
│
├── docs/
│   ├── 01-document-upload.md
│   ├── 02-text-extraction.md
│   ├── 03-text-cleaning.md
│   ├── 04-text-chunking.md
│   ├── 05-embedding-generation.md
│   ├── 06-vector-storage.md
│   └── 07-future-rag-implementation.md
│
├── uploads/
├── chroma_db/
│
├── test_cleaner.py
├── test_extraction.py
├── test_chunker.py
├── test_embedding.py
│
├── requirement.txt
├── .gitignore
└── README.md
```

---

## 📊 Current Project Status

<details open>
<summary><strong>✅ Completed implementation</strong></summary>

| Stage | Status |
|---|---|
| Document Upload | ✅ Complete |
| File Validation | ✅ Complete |
| PDF Extraction | ✅ Complete |
| DOCX Extraction | ✅ Complete |
| Text Cleaning | ✅ Complete |
| Text Chunking | ✅ Complete |
| Embedding Generation | ✅ Complete |
| ChromaDB Integration | ✅ Complete |
| Vector Persistence | ✅ Verified |

</details>

### Latest test results

```text
TOTAL CHUNKS:       2
TOTAL EMBEDDINGS:   2
VECTOR DIMENSIONS:  768
TOTAL RECORDS:      2

PERSISTENCE TEST:   SUCCESS
```

---

## 🛣️ What's Next? — Roadmap

The individual ingestion stages are implemented and tested. Next, we will connect them into a complete workflow and build the retrieval side of RAG.

```mermaid
flowchart TD
    A["✅ Individual Ingestion Stages"]
    B["🔜 Pipeline Orchestration"]
    C["🔜 Query Embedding"]
    D["🔜 Semantic Search"]
    E["🔜 Relevant Chunk Retrieval"]
    F["🔜 Context Preparation"]
    G["🔜 LLM Integration"]
    H["🎯 Complete RAG Application"]

    A --> B --> C --> D --> E --> F --> G --> H

    style A fill:#15803d,color:#fff
    style H fill:#2563eb,color:#fff
```

| Upcoming feature | Purpose |
|---|---|
| Pipeline Orchestration | Connect ingestion services into one automated workflow |
| Query Embedding | Convert user questions into vectors |
| Semantic Search | Find relevant document chunks |
| Retrieval | Return the most relevant content |
| Context Preparation | Prepare retrieved content for the LLM |
| LLM Integration | Generate context-aware answers |
| OCR | Support scanned documents |

---

## 🧠 Ingestion vs RAG

**Document ingestion is not the complete RAG system. It is the preparation stage.**

```mermaid
flowchart TD
    subgraph INGESTION["DOCUMENT INGESTION"]
        A["PDF / DOCX"] --> B["Extract and Clean"]
        B --> C["Chunk and Embed"]
        C --> D[("Vector Database")]
    end

    subgraph RETRIEVAL["RETRIEVAL & GENERATION"]
        E["User Query"] --> F["Query Embedding"]
        F --> G["Semantic Search"]
        D --> G
        G --> H["Relevant Chunks"]
        H --> I["LLM"]
        I --> J["Answer"]
    end

    style D fill:#15803d,color:#fff
    style J fill:#2563eb,color:#fff
```

- **Ingestion:** Prepares and stores document knowledge.
- **Retrieval:** Finds relevant information for a question.
- **Generation:** Uses retrieved information to produce an answer.

Together, these form the RAG workflow.

---

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/shubhamktiwari2004/document-ingestion-pipeline.git DocumentFlow
```

### 2. Navigate into the project

```bash
cd DocumentFlow
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirement.txt
```

### 5. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

### 6. Open API documentation

Visit:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Upload PDF or DOCX files using the Swagger interface.

---

## 📚 Detailed Documentation

Want to understand how each phase is implemented?

Explore the individual technical documentation:

| Documentation | Details |
|---|---|
| [01 – Document Upload](docs/01-document-upload.md) | Upload and validation |
| [02 – Text Extraction](docs/02-text-extraction.md) | PDF and DOCX extraction |
| [03 – Text Cleaning](docs/03-text-cleaning.md) | Text normalization |
| [04 – Text Chunking](docs/04-text-chunking.md) | Tokenization and overlap |
| [05 – Embedding Generation](docs/05-embedding-generation.md) | BGE and FastEmbed |
| [06 – Vector Storage](docs/06-vector-storage.md) | ChromaDB persistence |
| [07 – Future RAG](docs/07-future-rag-implementation.md) | Retrieval and generation roadmap |

---

## 🎯 Project Goal

Build a complete document-based question-answering system where users can upload documents and ask questions about their contents.

**Current milestone:** Individual document ingestion stages successfully implemented and tested.

**Next milestone:** Pipeline orchestration, semantic retrieval and LLM integration.

---

<p align="center">

**DocumentFlow — Turning documents into searchable knowledge.**

Built with Python 🐍

</p>
