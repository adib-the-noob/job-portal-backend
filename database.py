from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from config import settings

from models.job import Job
from models.user import User


async def init_database():
    """Initialize database connection and Beanie"""
    # Create MongoDB client
    client = AsyncIOMotorClient(settings.MONGO_URI)

    # Initialize Beanie with database and document models
    await init_beanie(
        database=client[settings.DB_NAME],
        document_models=[Job, User]
    )

    return client
