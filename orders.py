from client import get_binance_client
def place_futures_order(symbol, side, order_type, quantity, price=None):
    client = get_binance_client()
    if not client:
        return

    try:
        side = side.upper()
        order_type = order_type.upper()
        symbol = symbol.upper()  # e.g., 'BTCUSDT'

        if order_type == "MARKET":
            # Market orders execute immediately at current price
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
        elif order_type == "LIMIT":
            # Limit orders require a specific price
            if not price:
                print(" Error: Price is required for LIMIT orders.")
                return
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'  # Good Till Cancelled
            )

        print(f" Order Placed Successfully! Order ID: {order['orderId']}")
        return order

    except Exception as e:
        print(f"Failed to place order: {e}")
        return None
if __name__ == "__main__":
    # Test a small Market Buy for Bitcoin
    # WARNING: Ensure you have enough Testnet USDT balance!
    place_futures_order("BTCUSDT", "BUY", "MARKET", 0.001)