
from pymongo import AsyncMongoClient

from app.core.config import settings


# Create the MongoDB client.
client = AsyncMongoClient(settings.mongodb_url)

# Select the DocuMind database.
database = client[settings.mongodb_database]


async def connect_to_mongodb():
    # Check whether MongoDB is reachable.
    await client.admin.command("ping")

    print("Connected to MongoDB successfully!")


async def close_mongodb_connection():
    # Close the MongoDB connection.
    await client.close()

    print("MongoDB connection closed.")
