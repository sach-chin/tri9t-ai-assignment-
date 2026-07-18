from sqlalchemy.orm import Session

from app.models.selection import Selection
from app.models.selection_node import SelectionNode


class SelectionRepository:

    @staticmethod
    def create(
        db: Session,
        name: str,
        version_id: int,
        node_ids: list[int]
    ):

        selection = Selection(
            name=name,
            version_id=version_id
        )

        db.add(selection)
        db.commit()
        db.refresh(selection)

        for node_id in node_ids:

            mapping = SelectionNode(
                selection_id=selection.id,
                node_id=node_id
            )

            db.add(mapping)

        db.commit()

        return selection

    @staticmethod
    def get_by_id(
        db: Session,
        selection_id: int
    ):

        return (
            db.query(Selection)
            .filter(
                Selection.id == selection_id
            )
            .first()
        )
    
    @staticmethod
    def get_node_contents(
        db: Session,
        selection_id: int
    ):

        selection = (
            db.query(Selection)
            .filter(
                Selection.id == selection_id
            )
            .first()
        )

        texts = []

        for mapping in selection.nodes:

            texts.append(
                f"{mapping.node.title}\n{mapping.node.content}"
            )

        return "\n\n".join(texts), selection.version_id
    
    @staticmethod
    def get_selection_ids_by_node(
        db: Session,
        node_id: int
    ):

        rows = (
            db.query(SelectionNode)
            .filter(
                SelectionNode.node_id == node_id
            )
            .all()
        )

        return [
            row.selection_id
            for row in rows
        ]