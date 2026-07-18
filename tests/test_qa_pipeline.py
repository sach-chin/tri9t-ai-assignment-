from app.database.database import SessionLocal

from app.models.document import Document
from app.models.version import Version
from app.models.document_node import DocumentNode
from app.models.qa import QA

from app.pipeline.qa_pipeline import QAPipeline


db = SessionLocal()

pipeline = QAPipeline(db)

pipeline.process()

db.close()