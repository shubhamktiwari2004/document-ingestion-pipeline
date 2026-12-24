from uuid import UUID, uuid4
from typing import Optional
from pydantic import BaseModel, Field


class DocumentChunk(BaseModel):
    chunk_id: UUID = Field(default_factory=uuid4)
    document_id: UUID
    chunk_index: int
    text: str
    source_filename: str

    page_number: Optional[int] = None
    paragraph_number: Optional[int] = None

    table_number: Optional[int] = None
