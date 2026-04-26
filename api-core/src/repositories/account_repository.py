from uuid import UUID
from src.models import Account

class AccountRepository:
    
    async def get_all_by_user(self, keycloak_sub: UUID) -> list[Account]:
        return await Account.find(Account.keycloak_sub == keycloak_sub).to_list() 
    
    async def get_by_id(self, id: str, keycloak_sub: UUID) -> Account | None:
        return await Account.find_one(
            Account.id == id,
            Account.keycloak_sub == keycloak_sub
        )
    
    async def create(self, account: Account) -> Account:
        return await account.insert()
    
    async def update(self, account: Account) -> Account:
        return await account.save()
    
    async def delete(self, account: Account) -> None:
        await account.delete()