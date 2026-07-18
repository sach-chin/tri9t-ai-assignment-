from fastapi import FastAPI

from app.models.qa import QA
from app.database.database import Base, engine
from app.models.document import Document
from app.models.version import Version
from app.models.document_node import DocumentNode
from app.api.document import router as document_router
from app.models.selection import Selection
from app.models.selection_node import SelectionNode
from app.api.selection import router as selection_router
from app.api.generation import router as generation_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tri9T AI Engineering Assignment",
    description="Document Processing Backend",
    version="1.0.0"
)
app.include_router(document_router)
app.include_router(selection_router)
app.include_router(generation_router)

@app.get("/")
def root():
    return {
        "message": "Tri9T AI Backend is running successfully!"
    }