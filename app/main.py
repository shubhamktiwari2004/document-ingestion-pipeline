from fastapi import FastAPI
from app.routes.upload import router as upload_router


app = FastAPI(
    title="Document Ingestion Pipeline",
    description="A standalone document ingestion pipeline built using Python and FastAPI.",
    version="1.0.0"
)

app.include_router(upload_router)


@app.get("/")
def home():
    return {"message": "Welcome to Document Ingestion Pipeline!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
