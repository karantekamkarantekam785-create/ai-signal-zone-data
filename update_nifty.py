import asyncio
import json
from pathlib import Path
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

NSE_URL = "https://mcp.nseindia.in/cmmkt/mcp"


async def main():
    async with streamable_http_client(NSE_URL) as streams:
        read_stream, write_stream = streams

        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools = await session.list_tools()
            result2 = await session.call_tool(
    "cm_get_live_market_data",
    {}
)

for item in result2.content:
    if item.type == "text":
        print("LIVE MARKET DATA:")
        print(item.text)
            print("AVAILABLE NSE TOOLS:")
            print([tool.name for tool in tools.tools])

            result = await session.call_tool(
                "cm_get_index_quote",
                {"indexName": "NIFTY 50"}
            )

            for item in result.content:
                if item.type == "text":
                    data = json.loads(item.text)
                    index = data["index"]

                    nifty_data = {
                        "symbol": "NIFTY 50",
                        "price": index.get("last"),
                        "change": index.get("change"),
                        "changePercent": index.get("percChange"),
                        "timestamp": data.get("nseTimestamp"),
                        "source": "NSE"
                    }

                    Path("nifty.json").write_text(
                        json.dumps(nifty_data, indent=2),
                        encoding="utf-8"
                    )

                    print(json.dumps(nifty_data, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
