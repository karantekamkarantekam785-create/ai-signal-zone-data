import yfinance as yf

data = yf.download(
    "^NSEI",
    period="5d",
    interval="5m",
    progress=False
)

if not data.empty:
    print("NIFTY 50 5-MINUTE CANDLES:")
    print(data.tail(10))
else:
    print("No candle data available from Yahoo Finance")

