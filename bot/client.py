from binance.um_futures import UMFutures

from bot.config import API_KEY, API_SECRET, BASE_URL
from bot.exceptions import BinanceClientError
from bot.logging_config import setup_logger


logger = setup_logger()


class BinanceClient:
    """
    Wrapper around the Binance UM Futures client.
    """

    def __init__(self):

        if not API_KEY or not API_SECRET:
            raise BinanceClientError(
                "API credentials are missing. Please check your .env file."
            )

        try:

            self.client = UMFutures(
                key=API_KEY,
                secret=API_SECRET,
                base_url=BASE_URL,
            )

            logger.info("Binance Futures client initialized successfully.")

        except Exception as e:

            logger.error(f"Client initialization failed: {e}")

            raise BinanceClientError(str(e))

    def get_client(self):

        return self.client