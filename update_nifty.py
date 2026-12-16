import asyncio
import json
from mcp import ClientSession
from mcp.client.streamable_http_import streamable_http_client

NSE_URL = "https://mcp.nseindia.in/cmmkt/mcp"

async def main():
    async with streamable_http_client(NSE_URL)

        read_stream, write_stream, _ = streams

        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            result = await session.call_tool(
                "cm_get_index_quote",
                {"indexName": "NIFTY 50"}
            )

            for item in result.content:
                if item.type == "text":
                    print(item.text)

if __name__ == "__main__":
    asyncio.run(main())

