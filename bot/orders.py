import uuid

from binance.exceptions import BinanceAPIException
from requests.exceptions import RequestException

from bot.client import get_client
from bot.logging_config import logger
from bot.config import MOCK_MODE
from bot.utils import retry_operation


def mock_response(
    symbol,
    side,
    order_type,
    quantity,
    price=None
):
    """
    Generate a fake Binance-like response.
    Useful when Binance Testnet is unavailable.
    """

    return {
        "orderId": str(uuid.uuid4())[:8],
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "status": "FILLED" if order_type == "MARKET" else "NEW",
        "executedQty": str(quantity),
        "avgPrice": str(price) if price else "MARKET_PRICE"
    }


@retry_operation
def place_market_order(
    symbol,
    side,
    quantity
):
    """
    Place MARKET order.
    Uses mock response if MOCK_MODE=True.
    """

    try:

        logger.info(
            f"REQUEST => MARKET | {symbol} | {side} | Qty={quantity}"
        )

        if MOCK_MODE:

            response = mock_response(
                symbol=symbol,
                side=side,
                order_type="MARKET",
                quantity=quantity
            )

            logger.info(
                f"MOCK RESPONSE => {response}"
            )

            return response

        client = get_client()

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(
            f"RESPONSE => {response}"
        )

        return response

    except BinanceAPIException as e:

        logger.error(
            f"BINANCE API ERROR => {str(e)}"
        )

        raise

    except RequestException as e:

        logger.error(
            f"NETWORK ERROR => {str(e)}"
        )

        raise

    except Exception as e:

        logger.error(
            f"GENERAL ERROR => {str(e)}"
        )

        raise


@retry_operation
def place_limit_order(
    symbol,
    side,
    quantity,
    price
):
    """
    Place LIMIT order.
    Uses mock response if MOCK_MODE=True.
    """

    try:

        logger.info(
            f"REQUEST => LIMIT | {symbol} | {side} | Qty={quantity} | Price={price}"
        )

        if MOCK_MODE:

            response = mock_response(
                symbol=symbol,
                side=side,
                order_type="LIMIT",
                quantity=quantity,
                price=price
            )

            logger.info(
                f"MOCK RESPONSE => {response}"
            )

            return response

        client = get_client()

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(
            f"RESPONSE => {response}"
        )

        return response

    except BinanceAPIException as e:

        logger.error(
            f"BINANCE API ERROR => {str(e)}"
        )

        raise

    except RequestException as e:

        logger.error(
            f"NETWORK ERROR => {str(e)}"
        )

        raise

    except Exception as e:

        logger.error(
            f"GENERAL ERROR => {str(e)}"
        )

        raise