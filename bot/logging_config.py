import logging
import os


def setup_logger():
    """
    Creates and returns a configured logger.
    Logs are written to both console and logs/trading.log
    """

    # Create logs folder if it doesn't exist
    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger("TradingBot")
    logger.propagate = False
    # Prevent duplicate handlers
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # File Handler
    file_handler = logging.FileHandler(
        "logs/trading.log",
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    # Console Handler
    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger