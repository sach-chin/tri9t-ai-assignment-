from app.repositories.document_node_repository import DocumentNodeRepository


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

        print(f"Old Version Nodes: {len(old_nodes)}")
        print(f"New Version Nodes: {len(new_nodes)}")

        print("\nNEW NODES\n")

        for title in new_map:

            if title not in old_map:

                print(title)

        print("\nREMOVED NODES\n")

        for title in old_map:

            if title not in new_map:

                print(title)

        print("\nMODIFIED NODES\n")

        for title in old_map:

            if title in new_map:

                if old_map[title].node_hash != new_map[title].node_hash:

                    print(title)