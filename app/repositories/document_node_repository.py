from sqlalchemy.orm import Session

from app.models.document_node import DocumentNode


class DocumentNodeRepository:

    @staticmethod
    def create(
        db: Session,
        version_id: int,
        parent_node_id: int | None,
        node_type: str,
        title: str |None,
        content: str | None,
        level: int | None,
        node_hash: str
    ):

        node = DocumentNode(
            version_id=version_id,
            parent_node_id=parent_node_id,
            node_type=node_type,
            title=title,
            content=content,
            level=level,
            node_hash=node_hash
        )

        db.add(node)
        db.commit()
        db.refresh(node)

        return node

    @staticmethod
    def get_by_version(
        db: Session,
        version_id: int
    ):

        return (
            db.query(DocumentNode)
            .filter(
                DocumentNode.version_id == version_id
            )
            .all()
        )
    
    @staticmethod
    def get_by_id(
        db: Session,
        node_id: int
    ):

        return (
            db.query(DocumentNode)
            .filter(DocumentNode.id == node_id)
            .first()
        )
    
    @staticmethod
    def get_all(
        db: Session
    ):

        return db.query(DocumentNode).all()