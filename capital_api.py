import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("CAPITAL_API_KEY")
BASE_URL = "https://api-capital.backend-capital.com/api/v1"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def get_account_info():
    url = f"{BASE_URL}/accounts"
    r = requests.get(url, headers=HEADERS)
    return r.json()

def place_order(symbol, direction, size):
    url = f"{BASE_URL}/orders"
    data = {
        "symbol": symbol,
        "direction": direction,
        "amount": size
    }
    r = requests.post(url, json=data, headers=HEADERS)
    return r.json()