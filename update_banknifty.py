import json
from pathlib import Path
import yfinance as yf


def main():
    data = yf.download(
        "^NSEBANK",
        period="5d",
        interval="5m",
        progress=False
    )

    if data.empty:
        print("BANK NIFTY DATA NOT AVAILABLE")
        return

    close_data = data["Close"]

    close = (
        close_data.iloc[:, 0]
        if hasattr(close_data, "columns")
        else close_data
    ).dropna()

    if len(close) < 22:
        print("Not enough BANK NIFTY data")
        return

    ema9 = close.ewm(span=9, adjust=False).mean()
    ema21 = close.ewm(span=21, adjust=False).mean()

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

    rs = avg_gain / avg_loss.replace(0, float("nan"))
    rsi = 100 - (100 / (1 + rs))

    last_ema9 = float(ema9.iloc[-1])
    last_ema21 = float(ema21.iloc[-1])
    last_rsi = float(rsi.iloc[-1])
        prev_ema9 = float(ema9.iloc[-2])
    prev_ema21 = float(ema21.iloc[-2])
    prev_rsi = float(rsi.iloc[-2])
    
    signal = "WAIT"

    import json
from pathlib import Path
import yfinance as yf


def main():
    data = yf.download(
        "^NSEBANK",
        period="5d",
        interval="5m",
        progress=False
    )

    if data.empty:
        print("BANK NIFTY DATA NOT AVAILABLE")
        return

    close_data = data["Close"]

    close = (
        close_data.iloc[:, 0]
        if hasattr(close_data, "columns")
        else close_data
    ).dropna()

    if len(close) < 22:
        print("Not enough BANK NIFTY data")
        return

    ema9 = close.ewm(span=9, adjust=False).mean()
    ema21 = close.ewm(span=21, adjust=False).mean()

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

    rs = avg_gain / avg_loss.replace(0, float("nan"))
    rsi = 100 - (100 / (1 + rs))

    last_ema9 = float(ema9.iloc[-1])
    last_ema21 = float(ema21.iloc[-1])
    last_rsi = float(rsi.iloc[-1])
        prev_ema9 = float(ema9.iloc[-2])
    prev_ema21 = float(ema21.iloc[-2])
    prev_rsi = float(rsi.iloc[-2])
    
    signal = "WAIT"

    if last_ema9 > last_ema21 and 50 <= last_rsi <= 70:
        signal = "BUY"
    elif last_ema9 < last_ema21 and 30 <= last_rsi < 50:
        signal = "SELL"

    result = {
        "symbol": "BANK NIFTY",
        "price": round(float(close.iloc[-1]), 2),
        "ema9": round(last_ema9, 2),
        "ema21": round(last_ema21, 2),
        "rsi14": round(last_rsi, 2),
        "signal": signal,
        "source": "Yahoo Finance ^NSEBANK"
    }

    Path("banknifty.json").write_text(
        json.dumps(result, indent=2),
        encoding="utf-8"
    )

    print("BANK NIFTY RESULT:")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

    result = {
        "symbol": "BANK NIFTY",
        "price": round(float(close.iloc[-1]), 2),
        "ema9": round(last_ema9, 2),
        "ema21": round(last_ema21, 2),
        "rsi14": round(last_rsi, 2),
        "signal": signal,
        "source": "Yahoo Finance ^NSEBANK"
    }

    Path("banknifty.json").write_text(
        json.dumps(result, indent=2),
        encoding="utf-8"
    )

    print("BANK NIFTY RESULT:")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
