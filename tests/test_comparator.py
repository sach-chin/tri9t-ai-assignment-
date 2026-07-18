from app.database.database import SessionLocal

from app.models.document import Document
from app.models.version import Version
from app.models.document_node import DocumentNode

from app.versioning.comparator import VersionComparator


db = SessionLocal()

comparator = VersionComparator(db)

comparator.compare(
    old_version_id=1,
    new_version_id=2
)

db.close()