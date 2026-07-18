from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.generation_service import GenerationService

router = APIRouter(
    prefix="/generation",
    tags=["Generation"]
)


@router.post("/{selection_id}")
def generate(
    selection_id: int,
    db: Session = Depends(get_db)
):

    service = GenerationService(db)

    return service.generate(selection_id)

@router.get("/{selection_id}")
def get_generation(
    selection_id: int,
    db: Session = Depends(get_db)
):

    service = GenerationService(db)

    return service.get_generation(selection_id)