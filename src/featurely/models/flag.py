from featurely.schemas.flags import FlagType
from typing import Optional, get_args, Any
from sqlalchemy import String, Text, Enum as SQLEnum, JSON
from sqlalchemy.orm import Mapped, mapped_column
from featurely.config.database import Base

FlagValue = bool | str | int | float | dict[str, Any] | list[Any]


class Flag(Base):
    __tablename__ = "flags"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(255), nullable=False)

    description: Mapped[Optional[str]] = mapped_column(Text)

    enabled: Mapped[bool] = mapped_column(default=True, nullable=False)

    flag_type: Mapped[FlagType] = mapped_column(
        SQLEnum(*get_args(FlagType)),
        default="boolean",
        nullable=False,
    )

    value: Mapped[FlagValue] = mapped_column(JSON, default=False, nullable=False)
