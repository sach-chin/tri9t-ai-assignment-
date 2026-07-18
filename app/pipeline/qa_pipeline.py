from app.llm.qa_generator import QAGenerator
from app.repositories.document_node_repository import DocumentNodeRepository
from app.repositories.qa_repository import QARepository


class QAPipeline:

    def __init__(self, db):
        self.db = db

    def process(self):

        nodes = DocumentNodeRepository.get_all(self.db)

        generator = QAGenerator()

        for node in nodes:

            if not node.content:
                continue

            qa = generator.generate(
                node.title,
                node.content
            )

            QARepository.create(
                db=self.db,
                node_id=node.id,
                question=qa["question"],
                answer=qa["answer"]
            )

        print("QA generation completed.")