from typing import get_args
from uuid import UUID, uuid4

from sqlalchemy import JSON, String, Text
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from featurely.config.database import Base
from featurely.schemas.flags import FlagType

FlagValue = bool | str | int | float | dict[str, "FlagValue"] | list["FlagValue"] | None


class Flag(Base):
    __tablename__ = "flags"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

    name: Mapped[str] = mapped_column(String(255), nullable=False)

    description: Mapped[str | None] = mapped_column(Text)

    enabled: Mapped[bool] = mapped_column(default=True, nullable=False)

    flag_type: Mapped[FlagType] = mapped_column(
        SQLEnum(*get_args(FlagType)),
        default="boolean",
        nullable=False,
    )

    value: Mapped[FlagValue] = mapped_column(JSON, default=False, nullable=False)

    default_value: Mapped[FlagValue] = mapped_column(JSON, default=None)
