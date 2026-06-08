import typer

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

from bot.response_formatter import (
    format_response
)

app = typer.Typer(
    help="Binance Futures Testnet Trading Bot"
)


@app.command()
def order(
    symbol: str = typer.Option(
        ...,
        "--symbol",
        help="Trading symbol (e.g. BTCUSDT)"
    ),
    side: str = typer.Option(
        ...,
        "--side",
        help="BUY or SELL"
    ),
    order_type: str = typer.Option(
        ...,
        "--order-type",
        help="MARKET or LIMIT"
    ),
    quantity: float = typer.Option(
        ...,
        "--quantity",
        help="Order quantity"
    ),
    price: float = typer.Option(
        None,
        "--price",
        help="Required for LIMIT orders"
    )
):
    """
    Place a MARKET or LIMIT order.
    """

    try:

        symbol = symbol.upper()

        side = validate_side(side)

        order_type = validate_order_type(order_type)

        quantity = validate_quantity(quantity)

        print("\n" + "=" * 45)
        print("ORDER REQUEST")
        print("=" * 45)

        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")

        if price:
            print(f"Price       : {price}")

        print("=" * 45)

        if order_type == "MARKET":

            response = place_market_order(
                symbol=symbol,
                side=side,
                quantity=quantity
            )

        else:

            price = validate_price(price)

            response = place_limit_order(
                symbol=symbol,
                side=side,
                quantity=quantity,
                price=price
            )

        formatted_response = format_response(
            response
        )

        print("\n" + "=" * 45)
        print("ORDER RESPONSE")
        print("=" * 45)

        print(
            f"Order ID      : {formatted_response['order_id']}"
        )

        print(
            f"Status        : {formatted_response['status']}"
        )

        print(
            f"Executed Qty  : {formatted_response['executed_qty']}"
        )

        print(
            f"Average Price : {formatted_response['average_price']}"
        )

        print("=" * 45)

        typer.echo("\nSUCCESS: Order placed successfully")

    except ValueError as e:

        typer.echo(
            f"\nVALIDATION ERROR: {str(e)}"
        )

    except Exception as e:

        typer.echo(
            f"\nFAILED: {str(e)}"
        )


if __name__ == "__main__":
    app()