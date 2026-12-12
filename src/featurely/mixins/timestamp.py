from datetime import UTC, datetime

from pydantic import Field


class TimestampMixin:
    created_at: datetime = Field(
        description="Stores the created_at timestamp of the flag",
        default_factory=lambda: datetime.now(UTC),
    )
    updated_at: datetime = Field(
        description="Stores the updated_at timestamp of the flag",
        default_factory=lambda: datetime.now(UTC),
    )
