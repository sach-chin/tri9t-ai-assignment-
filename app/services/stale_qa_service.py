from app.repositories.qa_repository import QARepository


class StaleQAService:

    def __init__(self, db):
        self.db = db

    def mark_stale(self, modified_nodes):

        for node in modified_nodes:

            qas = QARepository.get_by_node(
                self.db,
                node.id
            )

            for qa in qas:

                QARepository.mark_stale(
                    self.db,
                    qa.id
                )

        print("Stale QA updated.")