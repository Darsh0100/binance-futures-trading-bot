from binance.error import ClientError

from bot.client import BinanceClient
from bot.exceptions import BinanceClientError
from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:
    """
    Handles all order related operations.
    """

    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ):
        """
        Places a MARKET or LIMIT order.
        """

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        try:

            logger.info(f"Order Request: {params}")

            response = self.client.new_order(**params)

            logger.info(f"Order Response: {response}")

            return response

        except ClientError as e:

            logger.error(f"Binance API Error: {e}")

            raise BinanceClientError(str(e))