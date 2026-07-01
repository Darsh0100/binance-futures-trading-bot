"""
Custom exception classes for the Trading Bot.
"""


class ValidationError(Exception):
    """Raised when user input validation fails."""
    pass


class BinanceClientError(Exception):
    """Raised when Binance API/client errors occur."""
    pass