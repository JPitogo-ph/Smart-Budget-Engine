from uuid import UUID
from decimal import Decimal
from .model_enums import RecurrenceFrequency, Currency
from datetime import datetime, timezone
from beanie import Document
from pydantic import Field, BaseModel
import pymongo

class Alert(BaseModel):
    threshold_pct: int = Field(ge=0, le=100)
    notify_on_exceed: bool = Field(default=True)

class Budget(Document):
    keycloak_sub: UUID
    category: str = Field(max_length=32)
    limit: Decimal
    currency: Currency
    period: RecurrenceFrequency | None = Field(default=None)
    alerts: Alert
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "budgets"
        indexes = [
            [
                ("keycloak_sub", pymongo.ASCENDING),
                ("category", pymongo.ASCENDING)
            ]
        ]