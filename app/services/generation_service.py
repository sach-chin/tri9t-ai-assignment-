from app.mongodb.generation_repository import GenerationRepository
from app.repositories.selection_repository import SelectionRepository
from app.services.testcase_generator import TestCaseGenerator


class GenerationService:

    def __init__(self, db):

        self.db = db
        self.generator = TestCaseGenerator()

    def generate(
        self,
        selection_id: int
    ):

        content, version_id = (
            SelectionRepository.get_node_contents(
                self.db,
                selection_id
            )
        )

        result = self.generator.generate(content)

        GenerationRepository.save(
            selection_id,
            version_id,
            result
        )

        return {
            "message": "Test cases generated successfully."
        }
    
    def get_generation(
        self,
        selection_id: int
    ):

        document = GenerationRepository.get_by_selection(
            selection_id
        )

        if document is None:

            return {
                "message": "No generated test cases found."
            }

        return document