from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    Text
)
from sqlalchemy.orm import relationship

from app.database.database import Base


class QA(Base):

    __tablename__ = "qa"

    id = Column(Integer, primary_key=True)

    node_id = Column(
        Integer,
        ForeignKey("document_nodes.id"),
        nullable=False
    )

    question = Column(Text, nullable=False)

    answer = Column(Text, nullable=False)

    is_stale = Column(
        Boolean,
        default=False
    )

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    node = relationship("DocumentNode")