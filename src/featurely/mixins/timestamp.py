from datetime import datetime, timezone
from pydantic import BaseModel, Field


class TimestampMixin:
    created_at: datetime = Field(
        description="Stores the created_at timestamp of the flag",
        default_factory=lambda: datetime.now(timezone.utc),
    )
    updated_at: datetime = Field(
        description="Stores the updated_at timestamp of the flag",
        default_factory=lambda: datetime.now(timezone.utc),
    )
