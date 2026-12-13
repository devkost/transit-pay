import secrets
from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def generate_tickets_token() -> str:
    return secrets.token_urlsafe(16)


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    payment_id: Mapped[int] = mapped_column(ForeignKey("payments.id"), unique=True)
    token: Mapped[str] = mapped_column(
        String(256), default=generate_tickets_token, unique=True
    )
    issued_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(UTC).replace(tzinfo=None)
    )
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
