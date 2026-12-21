MIN_QTY = 1
MAX_QTY = 20


def validate_order_quantity(quantity):
    """Validates shop order quantity (1 to 20 items inclusive)."""
    if quantity is None:
        return False, "Order quantity is required."
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        return False, "Order quantity must be a whole number (integer)."
    if quantity < MIN_QTY or quantity > MAX_QTY:
        return False, f"Quantity {quantity} out of allowed range ({MIN_QTY}–{MAX_QTY})."
    return True, None


def calculate_order_total(quantity, unit_price):
    """
    Precondition:
        - quantity is a valid integer in [1, 20] and unit_price >= 0.
    Postcondition:
        - total >= 0 and total == quantity * unit_price.
    """
    qty_ok, qty_err = validate_order_quantity(quantity)
    if not qty_ok:
        return None, qty_err

    if isinstance(unit_price, bool) or not isinstance(unit_price, (int, float)) or unit_price < 0:
        return None, "Unit price must be a non-negative number."

    total = quantity * unit_price

    # Internal assumption verified with assertion
    assert total >= 0, "Internal invariant violated: total cannot be negative."

    return round(total, 2), None