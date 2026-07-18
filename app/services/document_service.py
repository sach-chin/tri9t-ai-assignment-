from pathlib import Path

from app.pipeline.document_pipeline import DocumentPipeline
from app.repositories.document_repository import DocumentRepository
from app.repositories.version_repository import VersionRepository
from app.utils.file_storage import FileStorage
from app.utils.hash_utils import HashUtils


class DocumentService:

    def __init__(self, db):
        self.db = db

    def process_upload(self, file):

        # Save PDF
        pdf_path = FileStorage.save_pdf(file)

        # Generate hash
        document_hash = HashUtils.sha256_file(pdf_path)

        filename = Path(file.filename).name

        # Find existing document
        document = DocumentRepository.get_by_name(
            self.db,
            filename
        )

        if document is None:

            document = DocumentRepository.create(
                self.db,
                filename
            )

            version_number = 1

        else:

            latest = VersionRepository.get_latest_version(
                self.db,
                document.id
            )

            version_number = latest.version_number + 1

        version = VersionRepository.create(
            db=self.db,
            document_id=document.id,
            version_number=version_number,
            pdf_path=pdf_path,
            document_hash=document_hash
        )
        pipeline = DocumentPipeline(
            db=self.db,
            pdf_path=pdf_path,
            version_id=version.id
        )

        pipeline.process()
        return {
            "document_id": document.id,
            "version_id": version.id,
            "version": version.version_number,
            "hash": document_hash
        }