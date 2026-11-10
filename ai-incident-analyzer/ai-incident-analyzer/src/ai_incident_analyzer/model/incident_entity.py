from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import String, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column

from ai_incident_analyzer.database import Base


class IncidentEntity(Base):

    __tablename__ = "incidents"

    incident_id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4())
    )

    service: Mapped[str] = mapped_column(String(100))

    error_code: Mapped[str] = mapped_column(String(100))

    message: Mapped[str] = mapped_column(Text)

    correlation_id: Mapped[str] = mapped_column(String(100))

    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )