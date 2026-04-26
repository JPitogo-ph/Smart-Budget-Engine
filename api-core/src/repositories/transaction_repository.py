from uuid import UUID
from src.models import Transaction

class TransactionRepository:
#-------------
#CRUD
#-------------

    async def get_all_by_user(self, keycloak_sub: UUID) -> list[Transaction]:
        return await Transaction.find(Transaction.keycloak_sub == keycloak_sub).sort("-Transaction.date").to_list()

    async def get_by_id(self, id: str, keycloak_sub: UUID) -> Transaction | None:
        return await Transaction.find_one(
            Transaction.id == id,
            Transaction.keycloak_sub == keycloak_sub
        )

    async def create(self, transaction: Transaction) -> Transaction:
        return await transaction.insert()

    async def update(self, transaction: Transaction) -> Transaction:
        return await transaction.save()

    async def delete(self, transaction: Transaction) -> None:
        await transaction.delete()