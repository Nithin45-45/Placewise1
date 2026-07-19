import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

async def main():
    client = AsyncIOMotorClient('mongodb://localhost:27017', serverSelectionTimeoutMS=2000)
    try:
        await client.admin.command('ping')
        print('connected')
    except Exception as exc:
        print(type(exc).__name__, exc)
    finally:
        client.close()

asyncio.run(main())
