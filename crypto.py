"""Crypto Tracker — by Shabd Vyas. Uses CoinGecko free API."""
import json, sys, urllib.request

def price(coin="bitcoin", currency="inr"):
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies={currency}"
    with urllib.request.urlopen(url, timeout=10) as r:
        data = json.load(r)
    print(f"{coin}: {data[coin][currency]} {currency.upper()}")

if __name__ == "__main__":
    price(sys.argv[1] if len(sys.argv) > 1 else "bitcoin")
