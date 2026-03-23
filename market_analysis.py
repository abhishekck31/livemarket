import requests
from datetime import datetime
import os
import json

API_KEY = os.getenv("MARKET_API_KEY")
SYMBOL = "NIFTYBEES.NS"

url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={SYMBOL}&apikey={API_KEY}"

try:
    response = requests.get(url, timeout=20)
    data = response.json()

    quote = data.get("Global Quote", {})

    price = quote.get("05. price", "N/A")
    change = quote.get("09. change", "0")
    change_percent = quote.get("10. change percent", "0%")

    trend = "Bullish 📈" if float(change) > 0 else "Bearish 📉"

    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

    analysis_text = f"""
Time: {timestamp}
Stock: {SYMBOL}
Price: {price}
Change: {change} ({change_percent})

Insight: {trend}
"""

    # Save text report
    with open("report.txt", "a") as f:
        f.write(analysis_text + "\n" + "="*50 + "\n")

    # Save structured JSON (better for future projects)
    os.makedirs("data", exist_ok=True)
    with open("data/latest.json", "w") as f:
        json.dump({
            "time": timestamp,
            "symbol": SYMBOL,
            "price": price,
            "change": change,
            "change_percent": change_percent,
            "trend": trend
        }, f, indent=2)

except Exception as e:
    print("Error:", e)

with open("README.md", "w") as f:
    f.write(f"# Live Market Analysis\n\n{analysis_text}")

