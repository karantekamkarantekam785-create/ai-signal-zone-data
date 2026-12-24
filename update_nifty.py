import asyncio 
import json 
from pathlib import Path
import yfinance as yf 
from mcp import ClientSession 
from mcp.client.streamable_http import streamable_http_client
NSE_URL = "https://mcp.nseindia.in/cmmkt/mcp"
async def main():
   async with streamable_http_client(NSE_URL) as streams:
    read_stream, write_stream = streams

    async with ClientSession(read_stream, write_stream) as session:
        await session.initialize()

        result = await session.call_tool(
            "cm_get_index_quote",
            {"indexName": "NIFTY 50"}
        )

        nifty_data = {}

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

        candles = yf.download(
            "^NSEI",
            period="5d",
            interval="5m",
            progress=False
        )

        if not candles.empty:

            close_data = candles["Close"]

            close = (
                close_data.iloc[:, 0]
                if hasattr(close_data, "columns")
                else close_data
            ).dropna()

            if len(close) >= 22:

                ema9 = close.ewm(
                    span=9,
                    adjust=False
                ).mean()

                ema21 = close.ewm(
                    span=21,
                    adjust=False
                ).mean()

                delta = close.diff()
                gain = delta.clip(lower=0)
                loss = -delta.clip(upper=0)

                avg_gain = gain.ewm(
                    alpha=1/14,
                    min_periods=14,
                    adjust=False
                ).mean()

                avg_loss = loss.ewm(
                    alpha=1/14,
                    min_periods=14,
                    adjust=False
                ).mean()

                rs = avg_gain / avg_loss.replace(
                    0,
                    float("nan")
                )

                rsi = 100 - (100 / (1 + rs))

                last_ema9 = float(ema9.iloc[-1])
                last_ema21 = float(ema21.iloc[-1])
                last_rsi = float(rsi.iloc[-1])

                prev_ema9 = float(ema9.iloc[-2])
                prev_ema21 = float(ema21.iloc[-2])
                prev_rsi = float(rsi.iloc[-2])

                signal = "WAIT"

                if (
                    last_ema9 > last_ema21
                    and prev_ema9 > prev_ema21
                    and 50 <= last_rsi <= 70
                    and prev_rsi >= 50
                ):
                    signal = "BUY"

                elif (
                    last_ema9 < last_ema21
                    and prev_ema9 < prev_ema21
                    and 30 <= last_rsi < 50
                    and prev_rsi < 50
                ):
                    signal = "SELL"

                nifty_data.update({
                    "ema9": round(last_ema9, 2),
                    "ema21": round(last_ema21, 2),
                    "rsi14": round(last_rsi, 2),
                    "signal": signal,
                    "candleTimestamp": close.index[-1].isoformat(),
                   "candleSource": "Yahoo Finance"
                })

        Path("nifty.json").write_text(
            json.dumps(nifty_data, indent=2),
            encoding="utf-8"
        )

        print("NIFTY 50 RESULT:")
        print(json.dumps(nifty_data, indent=2))
if __name__ == "__main__":
    asyncio.run(main())
