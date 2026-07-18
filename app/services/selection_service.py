from app.repositories.selection_repository import SelectionRepository


class SelectionService:

    def __init__(self, db):
        self.db = db

    def create_selection(
        self,
        name: str,
        version_id: int,
        node_ids: list[int]
    ):

        selection = SelectionRepository.create(
            db=self.db,
            name=name,
            version_id=version_id,
            node_ids=node_ids
        )

        return {
            "selection_id": selection.id,
            "name": selection.name,
            "version_id": selection.version_id
        }