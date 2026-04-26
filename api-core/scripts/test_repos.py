import asyncio
from uuid import UUID
from pymongo import AsyncMongoClient
from beanie import init_beanie
from src.models import Account, Transaction, Budget
from src.repositories import AccountRepository, TransactionRepository

TEST_USER = UUID("00000000-0000-0000-0000-000000000001")

async def test():
    client = AsyncMongoClient("mongodb://localhost:27017")
    await init_beanie(
        database=client["smart_budget"],
        document_models=[Account, Transaction, Budget]
    )

    account_repo = AccountRepository()
    transaction_repo = TransactionRepository()

    accounts = await account_repo.get_all_by_user(TEST_USER)
    print(f"Accounts: {len(accounts)}")
    for a in accounts:
        print(f"  {a.name} — {a.type}")

    transactions = await transaction_repo.get_all_by_user(TEST_USER)
    print(f"Transactions: {len(transactions)}")
    for t in transactions:
        print(f"  {t.category} — {t.amount} — {t.type}")

if __name__ == "__main__":
    asyncio.run(test())
