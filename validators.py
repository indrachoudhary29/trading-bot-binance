def validate_order_input(side, order_type, quantity):
    side = side.upper()
    order_type = order_type.upper()

    # 2. Check Side
    if side not in ["BUY", "SELL"]:
        print(f" Validation Error: '{side}' is not a valid side. Please use BUY or SELL.")
        return False

    # 3. Check Order Type
    if order_type not in ["MARKET", "LIMIT"]:
        print(f" Validation Error: '{order_type}' is not a valid type. Please use MARKET or LIMIT.")
        return False

    # 4. Check Quantity
    try:
        qty = float(quantity)
        if qty <= 0:
            print(" Validation Error: Quantity must be a positive number (greater than 0).")
            return False
    except ValueError:
        print(f" Validation Error: '{quantity}' is not a valid number.")
        return False

    # 5. If it survives all checks
    print(f"Input Validated: {side} {qty} units via {order_type} order.")
    return True
if __name__ == "__main__":
    # Test a correct input
    validate_order_input("buy", "market", "0.001")

    # Test an incorrect input
    validate_order_input("HOLD", "limit", "5")