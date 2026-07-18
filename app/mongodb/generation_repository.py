from datetime import datetime

from app.database.mongo import generation_collection


class GenerationRepository:

    @staticmethod
    def save(
        selection_id: int,
        version_id: int,
        generated_text: str
    ):

        document = {
            "selection_id": selection_id,
            "version_id": version_id,
            "generated_at": datetime.utcnow(),
            "is_stale": False,
            "generated_testcases": generated_text
        }

        generation_collection.insert_one(document)

        return document

    @staticmethod
    def get_by_selection(
        selection_id: int
    ):

        return generation_collection.find_one(
            {"selection_id": selection_id},
            {"_id": 0}
        )
    
    @staticmethod
    def mark_stale(
        selection_id: int
    ):

        generation_collection.update_many(
            {
                "selection_id": selection_id
            },
            {
                "$set": {
                    "is_stale": True
                }
            }
        )