from app.mongodb.generation_repository import GenerationRepository
from app.repositories.document_node_repository import DocumentNodeRepository
from app.repositories.selection_repository import SelectionRepository


class VersionComparator:

    def __init__(self, db):
        self.db = db

    def compare(
        self,
        old_version_id: int,
        new_version_id: int
    ):

        old_nodes = DocumentNodeRepository.get_by_version(
            self.db,
            old_version_id
        )

        new_nodes = DocumentNodeRepository.get_by_version(
            self.db,
            new_version_id
        )

        old_map = {
            node.title: node
            for node in old_nodes
        }

        new_map = {
            node.title: node
            for node in new_nodes
        }

        changes = {
            "new": [],
            "removed": [],
            "modified": []
        }

        print(f"Old Version Nodes: {len(old_nodes)}")
        print(f"New Version Nodes: {len(new_nodes)}")

        # -------------------------
        # NEW NODES
        # -------------------------
        print("\nNEW NODES\n")

        for title in new_map:

            if title not in old_map:

                print(title)
                changes["new"].append(new_map[title])

        # -------------------------
        # REMOVED NODES
        # -------------------------
        print("\nREMOVED NODES\n")

        for title in old_map:

            if title not in new_map:

                print(title)
                changes["removed"].append(old_map[title])

        # -------------------------
        # MODIFIED NODES
        # -------------------------
        print("\nMODIFIED NODES\n")

        for title in old_map:

            if title in new_map:

                old_node = old_map[title]
                new_node = new_map[title]

                if old_node.node_hash != new_node.node_hash:

                    print(title)

                    changes["modified"].append(new_node)

                    # Find selections containing the old node
                    selection_ids = SelectionRepository.get_selection_ids_by_node(
                        self.db,
                        old_node.id
                    )

                    # Mark generated test cases as stale
                    for selection_id in selection_ids:
                        GenerationRepository.mark_stale(selection_id)

        return changes