from sqlalchemy.orm import Session

from app.models.version import Version


class VersionRepository:

    @staticmethod
    def create(
        db: Session,
        document_id: int,
        version_number: int,
        pdf_path: str,
        document_hash: str
    ):

        version = Version(
            document_id=document_id,
            version_number=version_number,
            pdf_path=pdf_path,
            document_hash=document_hash
        )

        db.add(version)
        db.commit()
        db.refresh(version)

        return version

    @staticmethod
    def get_latest_version(
        db: Session,
        document_id: int
    ):

        return (
            db.query(Version)
            .filter(
                Version.document_id == document_id
            )
            .order_by(
                Version.version_number.desc()
            )
            .first()
        )