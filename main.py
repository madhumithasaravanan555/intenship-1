import requests
import time

def get_crypto_price(coin_id, currency="usd"):
    """Fetch crypto price from CoinGecko API"""
    url = f"https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": coin_id,
        "vs_currencies": currency
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get(coin_id, {}).get(currency, None)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

def main():
    coins = {
        "bitcoin": "BTC",
        "ethereum": "ETH", 
        "solana": "SOL"
    }
    currency = "usd"
    
    print("=== Crypto Price Tracker ===")
    print("Press Ctrl+C to stop\n")
    
    while True:
        print(f"Time: {time.strftime('%H:%M:%S')}")
        for coin_id, symbol in coins.items():
            price = get_crypto_price(coin_id, currency)
            if price is not None:
                print(f"{symbol}: ${price:,.2f}")
            else:
                print(f"{symbol}: Price not available")
        print("-" * 30)
        time.sleep(30)  # 30 seconds ku oru murai update

if __name__ == "__main__":
    main()