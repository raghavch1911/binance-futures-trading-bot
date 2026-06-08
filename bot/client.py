import os

from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")


def get_client():

    if not API_KEY or not API_SECRET:
        raise ValueError(
            "Missing Binance API credentials in .env"
        )

    client = Client(
        api_key=API_KEY,
        api_secret=API_SECRET,
        testnet=True
    )

    client.REQUEST_TIMEOUT = 10

    return client