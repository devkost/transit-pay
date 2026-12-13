import random

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def random_code() -> int:
    return random.randint(100000, 999999)


class Bus(Base):
    __tablename__ = "buses"

    id: Mapped[int] = mapped_column(primary_key=True)
    route_id: Mapped[int] = mapped_column(ForeignKey("routes.id"))
    code: Mapped[int] = mapped_column(
        Integer, default=random_code, unique=True, nullable=False
    )
    plate_number: Mapped[str] = mapped_column(String(16), unique=True)
