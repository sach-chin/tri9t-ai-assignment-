from sqlalchemy import Column, ForeignKey, Integer
from sqlalchemy.orm import relationship

from app.database.database import Base


class SelectionNode(Base):
    __tablename__ = "selection_nodes"

    id = Column(Integer, primary_key=True, index=True)

    selection_id = Column(
        Integer,
        ForeignKey("selections.id"),
        nullable=False
    )

    node_id = Column(
        Integer,
        ForeignKey("document_nodes.id"),
        nullable=False
    )

    selection = relationship(
        "Selection",
        back_populates="nodes"
    )

    node = relationship("DocumentNode")