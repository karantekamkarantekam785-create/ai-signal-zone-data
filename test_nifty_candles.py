from openchart import NSEData
from datetime import datetime
import requests
print("NSE DATA SOURCE TEST START")
nse = NSEData()
print("NSE SEARCH RESULT:", nse.search("NIFTY 50", "IDX"))
start = datetime(2026, 12, 18, 9, 15)
end = datetime(2026, 12, 18, 15, 30)

data = nse.historical(
    "NIFTY 50",
    "IDX",
    start,
    end,
    "5m"
)

if not data.empty:
    print("NIFTY 50 CANDLES:")
    print(data.tail(10))
else:
    print("No candle data available")

