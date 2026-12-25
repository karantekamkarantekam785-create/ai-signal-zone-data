import os
import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API_KEY = os.environ["TWELVE_DATA_API_KEY"]

PAIRS = ["EUR/USD", "GBP/USD", "USD/JPY"]

def ema(values, period):
    result = values[0]
    multiplier = 2 / (period + 1)
    for value in values[1:]:
        result = value * multiplier + result * (1 - multiplier)
    return result

def rsi(values, period=14):
    gains = []
    losses = []

    for i in range(1, len(values)):
        change = values[i] - values[i - 1]
        gains.append(max(change, 0))
        losses.append(max(-change, 0))

    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period

    if avg_loss == 0:
        return 100

    return 100 - (100 / (1 + avg_gain / avg_loss))

results = {}

for pair in PAIRS:
    params = {
        "symbol": pair,
        "interval": "15min",
        "outputsize": 120,
        "order": "asc",
        "timezone": "UTC",
        "apikey": API_KEY
    }

    url = "https://api.twelvedata.com/time_series?" + urllib.parse.urlencode(params)

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "AI-Signal-Zone"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode())

    if "values" not in data:
        raise RuntimeError(f"{pair}: API error: {data.get('message', data)}")

    candles = data["values"]

    if len(candles) < 40:
        raise RuntimeError(f"{pair}: Not enough candle data")

    # Latest candle is excluded until it is confirmed closed.
    candles = candles[:-1]

    closes = [float(candle["close"]) for candle in candles]

    ema9 = ema(closes, 9)
    ema21 = ema(closes, 21)
    rsi14 = rsi(closes)

    signal = "WAIT"

    if ema9 > ema21 and 50 <= rsi14 <= 68:
        signal = "BUY"
    elif ema9 < ema21 and 32 <= rsi14 < 50:
        signal = "SELL"

    results[pair] = {
        "symbol": pair,
        "price": closes[-1],
        "ema9": round(ema9, 6),
        "ema21": round(ema21, 6),
        "rsi14": round(rsi14, 2),
        "signal": signal,
        "candleTimestamp": candles[-1]["datetime"],
        "source": "Twelve Data",
        "timeframe": "15min"
    }

output = {
    "updatedAt": datetime.now(timezone.utc).isoformat(),
    "markets": results
}

with open("forex.json", "w") as file:
    json.dump(output, file, indent=2)

print(json.dumps(output, indent=2))￼Enter
