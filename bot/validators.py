import re

from bot.exceptions import ValidationError


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.
    """

    if not symbol:
        raise ValidationError("Symbol cannot be empty.")

    symbol = symbol.upper().strip()

    # Allow only uppercase letters and numbers
    if not re.fullmatch(r"[A-Z0-9]+", symbol):
        raise ValidationError(
            "Invalid symbol format. Example: BTCUSDT"
        )

    return symbol


def validate_side(side: str) -> str:
    """
    Validate BUY / SELL.
    """

    if not side:
        raise ValidationError("Side cannot be empty.")

    side = side.upper().strip()

    if side not in VALID_SIDES:
        raise ValidationError(
            f"Invalid side '{side}'. Allowed values: BUY or SELL."
        )

    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate MARKET / LIMIT.
    """

    if not order_type:
        raise ValidationError("Order type cannot be empty.")

    order_type = order_type.upper().strip()

    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Invalid order type '{order_type}'. Allowed values: MARKET or LIMIT."
        )

    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Quantity must be greater than zero.
    """

    try:
        quantity = float(quantity)
    except (ValueError, TypeError):
        raise ValidationError("Quantity must be a valid number.")

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    return quantity


def validate_price(price: float | None) -> float | None:
    """
    Price must be greater than zero.
    """

    if price is None:
        return None

    try:
        price = float(price)
    except (ValueError, TypeError):
        raise ValidationError("Price must be a valid number.")

    if price <= 0:
        raise ValidationError("Price must be greater than zero.")

    return price