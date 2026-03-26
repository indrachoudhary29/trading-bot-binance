import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()


def get_binance_client():

    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_SECRET_KEY')

    if not api_key or not api_secret:
        print("Error: API Keys not found in .env file!")
        return None
    client = Client(api_key, api_secret, testnet=True)
    return client


if __name__ == "__main__":
    client = get_binance_client()
    if client:
        try:

            balances = client.futures_account_balance()
            usdt_balance = "0.00"
            for item in balances:
                if item['asset'] == 'USDT':
                    usdt_balance = item['balance']
                    break

            print(" Connection Successful!")
            print(f" Testnet USDT Balance: {usdt_balance} USDT")

        except Exception as e:
            print(f" Connection Failed: {e}")