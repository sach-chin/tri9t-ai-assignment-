from sqlalchemy.orm import Session

from app.models.document import Document


class DocumentRepository:

    @staticmethod
    def get_by_name(db: Session, name: str):
        return (
            db.query(Document)
            .filter(Document.name == name)
            .first()
        )

    @staticmethod
    def create(db: Session, name: str):

        document = Document(name=name)

        db.add(document)
        db.commit()
        db.refresh(document)

        return document