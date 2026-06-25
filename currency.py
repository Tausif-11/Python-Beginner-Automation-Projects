import requests

# Suggestion: Have students sign up at freecurrencyapi.com to get their own key
API_KEY = 'YOUR_FREE_CURRENCY_API_KEY_HERE'
BASE_URL = f"https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}"

CURRENCIES = ["USD", "CAD", "EUR", "AUD", "CNY", "JPY", "GBP", "CHF", "NZD", "SEK", "NOK", "MXN", "SGD", "HKD", "KRW", "INR"]

def convert_currency(base):
    currencies = ",".join(CURRENCIES)
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"
    try:
        response = requests.get(url)
        data = response.json()
        return data["data"]
    except Exception:
        print("Invalid currency or network error.")
        return None

while True:
    base = input("Enter the base currency (q for quit): ").upper()

    if base == "Q":
        break

    data = convert_currency(base)
    if not data:
        continue

    # Remove the base currency from results to avoid showing redundant data (e.g., USD: 1.0)
    if base in data:
        del data[base]
        
    for ticker, value in data.items():
        print(f"{ticker}: {value}")