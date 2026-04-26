from uuid import UUID
from src.models import Budget

class BudgetRepository:

    async def get_all_by_user(self, keycloak_sub: UUID) -> list[Budget]:
        return await Budget.find(Budget.keycloak_sub == keycloak_sub).to_list()

    async def get_by_id(self, id: str, keycloak_sub: UUID) -> Budget | None:
        return await Budget.find_one(
            Budget.id == id,
            Budget.keycloak_sub == keycloak_sub
        )
    
    async def create(self, budget: Budget) -> Budget:
        return await budget.insert()
    
    async def update(self, budget: Budget) -> Budget:
        return await budget.save()
    
    async def delete(self, budget: Budget) -> None:
        await budget.delete()