from beanie import Document, PydanticObjectId
from uuid import UUID
from bson import Decimal128
from pydantic import Field, BaseModel, StringConstraints, field_validator
from decimal import Decimal
from .model_enums import Currency, RecurrenceFrequency
from datetime import datetime, timezone
from typing import Annotated
import pymongo

class AccountEmbedded(BaseModel):
    account_id: PydanticObjectId
    name: str
    type: str
    currency: Currency

Tag = Annotated[str,
                StringConstraints(min_length=1, max_length=32)]

class Transaction(Document):
    keycloak_sub: UUID
    account: AccountEmbedded
    amount: Decimal = Field(ge=0.0)
    type: str = Field(max_length=32)
    category: str = Field(max_length=32)
    tags: list[Tag] = Field(
        default_factory=list,
        max_length=10
        )
    notes: str | None = Field(default=None, max_length=128)
    date: datetime = Field(default_factory=datetime.now) #TODO: Return YYYY/MM/DD in respones
    recurrence_frequency: RecurrenceFrequency | None = Field(default=None)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    @field_validator("amount", mode="before")
    @classmethod
    def convert_decimal128(cls, value):
        if isinstance(value, Decimal128):
            return value.to_decimal()
        return value

    class Settings:
        name = "transactions"
        indexes = [
            [
                ("keycloak_sub", pymongo.ASCENDING),
                ("date", pymongo.DESCENDING)
            ],
            [
                ("keycloak_sub", pymongo.ASCENDING),
                ("category", pymongo.ASCENDING)
            ],
            [
                ("keycloak_sub", pymongo.ASCENDING),
                ("account.account_id", pymongo.ASCENDING)
            ]
        ]

