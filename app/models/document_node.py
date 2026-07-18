from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.database.database import Base


class DocumentNode(Base):
    __tablename__ = "document_nodes"

    id = Column(Integer, primary_key=True, index=True)

    version_id = Column(
        Integer,
        ForeignKey("versions.id"),
        nullable=False
    )

    parent_node_id = Column(
        Integer,
        ForeignKey("document_nodes.id"),
        nullable=True
    )

    node_type = Column(String, nullable=False)

    title = Column(String, nullable=True)

    content = Column(Text, nullable=True)

    level = Column(Integer, nullable=True)

    node_hash = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    version = relationship("Version", back_populates="nodes")

    parent = relationship(
        "DocumentNode",
        remote_side=[id],
        back_populates="children"
    )

    children = relationship(
        "DocumentNode",
        back_populates="parent"
    )