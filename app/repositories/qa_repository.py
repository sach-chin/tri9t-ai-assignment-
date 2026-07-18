from sqlalchemy.orm import Session

from app.models.qa import QA


class QARepository:

    @staticmethod
    def create(
        db: Session,
        node_id: int,
        question: str,
        answer: str
    ):

        qa = QA(
            node_id=node_id,
            question=question,
            answer=answer
        )

        db.add(qa)
        db.commit()
        db.refresh(qa)

        return qa

    @staticmethod
    def get_by_node(
        db: Session,
        node_id: int
    ):

        return (
            db.query(QA)
            .filter(QA.node_id == node_id)
            .all()
        )

    @staticmethod
    def get_stale(
        db: Session
    ):

        return (
            db.query(QA)
            .filter(QA.is_stale == True)
            .all()
        )

    @staticmethod
    def mark_stale(
        db: Session,
        qa_id: int
    ):

        qa = db.query(QA).get(qa_id)

        qa.is_stale = True

        db.commit()

    @staticmethod
    def update(
        db: Session,
        qa: QA,
        question: str,
        answer: str
    ):

        qa.question = question
        qa.answer = answer
        qa.is_stale = False

        db.commit()