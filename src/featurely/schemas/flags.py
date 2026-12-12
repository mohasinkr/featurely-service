from featurely.schemas.base import BaseSchema
from typing import Literal
from uuid import UUID

from pydantic import Field, JsonValue, model_validator

from featurely.mixins.timestamp import TimestampMixin

FlagType = Literal["boolean", "string", "number", "json"]


class FlagBase(BaseSchema):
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
    flag_type: FlagType = Field(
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
        if self.flag_type == "boolean":
            if not isinstance(self.value, bool):
                raise ValueError("Value must be a boolean")
        if self.flag_type == "string":
            if not isinstance(self.value, str):
                raise ValueError("Value must be a string")
        if self.flag_type == "number":
            if not isinstance(self.value, (int, float)):
                raise ValueError("Value must be a number")
        if self.flag_type == "json":
            pass

        return self


class FlagCreate(FlagBase):
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "dark_mode",
                    "description": "A very nice feature flag",
                    "flag_type": "boolean",
                    "default_value": True,
                    "value": False,
                    "enabled": True,
                }
            ]
        }
    }


class FlagResponse(FlagBase, TimestampMixin):
    id: UUID = Field(
        description="Stores the id of the flag",
    )


class FlagUpdate(BaseSchema):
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
    flag_type: FlagType | None = Field(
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
