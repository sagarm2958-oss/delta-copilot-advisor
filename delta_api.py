import requests

BASE_URL = "https://api.delta.exchange"


def get_products():
    response = requests.get(
        f"{BASE_URL}/v2/products"
    )
    return response.json()


def get_tickers():
    response = requests.get(
        f"{BASE_URL}/v2/tickers"
    )
    return response.json()
