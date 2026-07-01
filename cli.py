import argparse

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from bot.exceptions import (
    ValidationError,
    BinanceClientError,
)

console = Console()


def main():

    # Welcome Banner
    console.print(
        Panel.fit(
            "[bold cyan]Binance Futures Trading Bot[/bold cyan]\n"
            "[green]Python Developer Assignment[/green]",
            border_style="blue",
        )
    )

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (e.g., BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price (Required for LIMIT orders)"
    )

    args = parser.parse_args()

    try:

        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)

        if order_type == "LIMIT" and price is None:
            raise ValidationError("Price is required for LIMIT order.")

        # Order Summary
        summary_table = Table(title="Order Summary")

        summary_table.add_column("Field", style="cyan", no_wrap=True)
        summary_table.add_column("Value", style="green")

        summary_table.add_row("Symbol", symbol)
        summary_table.add_row("Side", side)
        summary_table.add_row("Order Type", order_type)
        summary_table.add_row("Quantity", str(quantity))

        if price is not None:
            summary_table.add_row("Price", str(price))

        console.print(summary_table)

        console.print("\n[yellow]Sending order to Binance Testnet...[/yellow]")

        manager = OrderManager()

        response = manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        console.print(
            "\n[bold green]✓ Order Placed Successfully[/bold green]"
        )

        response_table = Table(title="Order Response")

        response_table.add_column("Field", style="cyan", no_wrap=True)
        response_table.add_column("Value", style="green")

        response_table.add_row(
            "Order ID",
            str(response.get("orderId", "N/A"))
        )

        response_table.add_row(
            "Status",
            str(response.get("status", "N/A"))
        )

        response_table.add_row(
            "Executed Qty",
            str(response.get("executedQty", "N/A"))
        )

        response_table.add_row(
            "Average Price",
            str(response.get("avgPrice", "N/A"))
        )

        console.print(response_table)

    except ValidationError as e:

        console.print(
            f"\n[bold red]Validation Error:[/bold red] {e}"
        )

    except BinanceClientError as e:

        console.print(
            f"\n[bold red]Binance API Error:[/bold red] {e}"
        )

    except Exception as e:

        console.print(
            f"\n[bold red]Unexpected Error:[/bold red] {e}"
        )


if __name__ == "__main__":
    main()