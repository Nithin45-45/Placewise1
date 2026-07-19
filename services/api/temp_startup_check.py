import asyncio
from fastapi import FastAPI
from app.main import lifespan

async def main():
    async with lifespan(FastAPI()) as _:
        print('startup complete')

asyncio.run(main())
