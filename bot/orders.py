from bot.client import get_client
from bot.logging_config import logger

client = get_client()


def place_market_order(symbol, side, quantity):

    try:
        logger.info(
            f"MARKET ORDER => {symbol} {side} {quantity}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"MARKET RESPONSE => {order}")

        return order

    except Exception as e:
        logger.error(f"MARKET ERROR => {e}")
        raise


def place_limit_order(symbol, side, quantity, price):

    try:
        logger.info(
            f"LIMIT ORDER => {symbol} {side} {quantity} @ {price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

        logger.info(f"LIMIT RESPONSE => {order}")

        return order

    except Exception as e:
        logger.error(f"LIMIT ERROR => {e}")
        raise