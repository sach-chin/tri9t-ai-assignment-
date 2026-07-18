from sqlalchemy.orm import Session

from app.repositories.document_node_repository import DocumentNodeRepository
from app.utils.hash_utils import HashUtils


class HierarchyProcessor:

    def __init__(self, db: Session):
        self.db = db

    def save(
        self,
        tree: dict,
        version_id: int
    ):

        for child in tree["children"]:
            self._save_node(
                child,
                version_id,
                parent_node_id=None
            )

    def _save_node(
        self,
        node: dict,
        version_id: int,
        parent_node_id: int | None
    ):

        # Convert content list into one string
        content_text = "\n".join(
            item["text"]
            for item in node["content"]
        )

        # Generate node hash
        hash_input = (
            node["node_type"]
            + "\n"
            + node["title"]
            + "\n"
            + content_text
        )

        node_hash = HashUtils.sha256_text(hash_input)

        # Save current node
        saved_node = DocumentNodeRepository.create(
            db=self.db,
            version_id=version_id,
            parent_node_id=parent_node_id,
            node_type=node["node_type"],
            title=node["title"],
            content=content_text,
            level=node["level"],
            node_hash=node_hash
        )

        # Save children recursively
        for child in node["children"]:
            self._save_node(
                child,
                version_id,
                parent_node_id=saved_node.id
            )

    def print_tree(self, node, indent=0):

        print(" " * indent + f"- {node['title']}")

        # Print content (optional)
        for item in node["content"]:
            print(" " * (indent + 4) + item["text"][:60] + "...")

        # Print children recursively
        for child in node["children"]:
            self.print_tree(child, indent + 4)