from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.selection import SelectionRequest
from app.services.selection_service import SelectionService

router = APIRouter(
    prefix="/selections",
    tags=["Selections"]
)


@router.post("/")
def create_selection(
    request: SelectionRequest,
    db: Session = Depends(get_db)
):

    service = SelectionService(db)

    return service.create_selection(
        request.name,
        request.version_id,
        request.node_ids
    )