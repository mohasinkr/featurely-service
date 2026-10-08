from featurely.mixins.timestamp import TimestampMixin
from uuid import UUID
from typing import Literal, Any
from pydantic import BaseModel, Field, JsonValue, model_validator

FlagType = Literal["boolean", "string", "number", "json"]


class FlagBase(BaseModel):
    name: str = Field(
        description="Stores the name of the flag",
        max_length=255,
        min_length=1,
    )
    description: str = Field(
        description="Stores the description of the flag",
    )
    enabled: bool = Field(
        description="Stores the enabled status of the flag",
    )
    type: FlagType = Field(
        default="boolean",
        description="Stores the type of the flag",
    )
    default_value: str | int | float | bool | dict = Field(
        description="Stores the default value of the flag",
    )
    value: str | int | float | bool | JsonValue = Field(
        description="Stores the value of the flag",
    )

    @model_validator(mode="after")
    def validate_flag_type(self):
        if self.type == "boolean":
            if not isinstance(self.value, bool):
                raise ValueError("Value must be a boolean")
        if self.type == "string":
            if not isinstance(self.value, str):
                raise ValueError("Value must be a string")
        if self.type == "number":
            if not isinstance(self.value, (int, float)):
                raise ValueError("Value must be a number")
        if self.type == "json":
            pass


class FlagCreate(FlagBase):
    pass


class FlagResponse(FlagBase, TimestampMixin):
    id: UUID = Field(
        description="Stores the id of the flag",
    )


class FlagUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=255,
        description="Name of the flag",
    )
    description: str | None = Field(
        default=None,
        description="Description of the flag",
    )
    enabled: bool | None = Field(
        default=None,
        description="Whether the flag is enabled",
    )
    type: FlagType | None = Field(
        default=None,
        description="Type of the flag",
    )
    default_value: str | int | float | bool | JsonValue | None = Field(
        default=None,
        description="Default value of the flag",
    )
    value: str | int | float | bool | JsonValue | None = Field(
        default=None,
        description="Current value of the flag",
    )
