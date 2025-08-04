# my_client.py
import asyncio
from fastmcp import Client

client = Client("my_server.py")

async def call_tool():
    async with client:
        result = await client.call_tool("greet", {"name": "Ford"})
        print(result)

asyncio.run(call_tool())
