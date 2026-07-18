from pydantic import BaseModel


class SelectionRequest(BaseModel):

    name: str
    version_id: int
    node_ids: list[int]