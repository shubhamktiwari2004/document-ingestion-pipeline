from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class DocumentMetadata(BaseModel):
    document_id: UUID
    filename: str
    file_type: str
    file_size: int

    total_pages: Optional[int] = None

    title: Optional[str] = None
    author: Optional[str] = None
    subject: Optional[str] = None
    creator: Optional[str] = None
    producer: Optional[str] = None

    creation_date: Optional[datetime] = None
    modification_date: Optional[datetime] = None

    uploaded_at: datetime
    extracted_at: datetime


class PageContent(BaseModel):
    page_number: int
    text: str
    character_count: int


class ParagraphContent(BaseModel):
    paragraph_number: int
    text: str
    character_count: int


class TableContent(BaseModel):
    table_number: int
    rows: list[list[str]]


class ExtractedDocument(BaseModel):

    metadata: DocumentMetadata

    pages: list[PageContent] = Field(default_factory=list)

    paragraphs: list[ParagraphContent] = Field(default_factory=list)

    tables: list[TableContent] = Field(default_factory=list)
