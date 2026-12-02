from __future__ import annotations
import uuid
from datetime import datetime, date
from typing import Optional
from sqlalchemy import (
    String, DateTime, Date, ForeignKey, Uuid, UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
from app.core.timezone import utc_now


class Holiday(Base):
    __tablename__ = "holidays"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    organization_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True
    )
    holiday_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    reason: Mapped[str] = mapped_column(String(200), nullable=False)
    created_by: Mapped[Optional[uuid.UUID]] = mapped_column(
        Uuid, ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    __table_args__ = (
        UniqueConstraint("organization_id", "holiday_date", name="uq_org_holiday_date"),
    )

