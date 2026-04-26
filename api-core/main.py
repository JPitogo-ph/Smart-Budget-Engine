from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.models import Account, Budget, Transaction
from beanie import init_beanie
from pymongo import AsyncMongoClient
from src.core import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncMongoClient(settings.mongodb_uri)
    await init_beanie(
        database=client[settings.mongo_db_name],
        document_models=[Account, Transaction, Budget]
    )
    yield

    await client.close()

app = FastAPI(lifespan=lifespan)

@app.get('/')
def root():
    return 'Root'