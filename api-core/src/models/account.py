from beanie import Document
from uuid import UUID
from pydantic import Field
from model_enums import Currency
from datetime import datetime, timezone

class Account(Document):
    keycloak_sub: UUID
    name: str = Field(max_length=64)
    type: str = Field(max_length=32)
    currency: Currency = Field(default=Currency.PHP)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "accounts"