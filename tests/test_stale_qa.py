from app.database.database import SessionLocal

from app.models.document import Document
from app.models.version import Version
from app.models.document_node import DocumentNode
from app.models.qa import QA

from app.versioning.comparator import VersionComparator
from app.services.stale_qa_service import StaleQAService


db = SessionLocal()

comparator = VersionComparator(db)

changes = comparator.compare(
    old_version_id=1,
    new_version_id=2
)

service = StaleQAService(db)

service.mark_stale(
    changes["modified"]
)

db.close()