from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

client = AsyncIOMotorClient(settings.uri)
db = client[settings.database]
users_collection = db["users"]

async def ensure_indexes():
	await users_collection.create_index("email", unique=True)