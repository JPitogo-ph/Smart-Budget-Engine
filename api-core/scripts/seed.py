import asyncio
from uuid import UUID
from decimal import Decimal
from datetime import date, datetime, timezone
from pymongo import AsyncMongoClient
from beanie import init_beanie

from src.models import Account, Transaction, Budget, Currency, RecurrenceFrequency, AccountEmbedded

TEST_USER = UUID("00000000-0000-0000-0000-000000000001")

async def seed():
    client = AsyncMongoClient("mongodb://localhost:27017")
    await init_beanie(
        database=client["smart_budget"],
        document_models=[Account, Transaction, Budget]
    )

    # clear existing seed data so script is safe to re-run
    await Account.find(Account.keycloak_sub == TEST_USER).delete()
    await Transaction.find(Transaction.keycloak_sub == TEST_USER).delete()
    await Budget.find(Budget.keycloak_sub == TEST_USER).delete()

    account = Account(
        keycloak_sub = TEST_USER,
        name = "Main Bank",
        type = "bank",
        currency = Currency.PHP,
    )
    await account.insert()

    assert account.id is not None #Pylance isn't happy about Transaction without this.

    transactions = [
        Transaction(
            keycloak_sub = TEST_USER,
            account = AccountEmbedded(
                account_id = account.id,
                name = account.name,
                type = account.type,
                currency = account.currency,
            ),
            amount = Decimal("1500.00"),
            type = "expense",
            category = "food",
            date = datetime.now(timezone.utc)
        ),
        Transaction(
            keycloak_sub = TEST_USER,
            account = AccountEmbedded(
                account_id = account.id,
                name = account.name,
                type = account.type,
                currency = account.currency,
            ),
            amount = Decimal("50000.00"),
            type = "income",
            category = "salary",
            recurrence_frequency = RecurrenceFrequency.MONTHLY,
            date = datetime.now(timezone.utc),
        ),
    ]

    for t in transactions:
        await t.insert()

    print("Seeded successfully")

if __name__ == "__main__":
    asyncio.run(seed())