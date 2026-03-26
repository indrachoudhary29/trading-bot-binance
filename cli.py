import sys
from validators import validate_order_input
from orders import place_futures_order


def main():
    print(" Binance Trading Bot CLI")

    # 1. Get user input
    symbol = input("Enter Symbol (e.g., BTCUSDT): ").upper()
    side = input("Enter Side (BUY/SELL): ").upper()
    order_type = input("Enter Order Type (MARKET/LIMIT): ").upper()
    quantity = input("Enter Quantity: ")

    price = None
    if order_type == "LIMIT":
        price = input("Enter Price: ")

    # 2. Validate the input using our security guard
    if not validate_order_input(side, order_type, quantity):
        print(" Order aborted due to invalid input.")
        return

    # 3. Place the order
    print(f"\nAttempting to place {order_type} {side} order for {quantity} {symbol}...")
    place_futures_order(symbol, side, order_type, float(quantity), price)


if __name__ == "__main__":
    main()