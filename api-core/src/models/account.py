from beanie import Document, Indexed
from uuid import UUID
from pydantic import Field
from .model_enums import Currency
from datetime import datetime, timezone
from typing import Annotated

class Account(Document):
    keycloak_sub: Annotated[UUID, Indexed(unique=True)]
    name: str = Field(max_length=64)
    type: str = Field(max_length=32)
    currency: Currency = Field(default=Currency.PHP)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings():
        name = "accounts"