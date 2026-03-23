import requests
from datetime import datetime

API_KEY = "WWUB7NTDZ6AU3PMZ"
SYMBOL = "AAPL"   # you can change to NIFTY, TSLA, etc.

url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol={SYMBOL}&apikey={API_KEY}"

response = requests.get(url)
data = response.json()

price = data["Global Quote"]["05. price"]
change = data["Global Quote"]["09. change"]
change_percent = data["Global Quote"]["10. change percent"]

analysis = f"""
Time: {datetime.now()}
Stock: {SYMBOL}
Price: {price}
Change: {change} ({change_percent})

Insight:
{'Bullish 📈' if float(change) > 0 else 'Bearish 📉'}
"""

# Save to file
with open("report.txt", "a") as f:
    f.write(analysis + "\n" + "="*50 + "\n")
