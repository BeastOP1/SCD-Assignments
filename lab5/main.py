from shopping_cart import ShoppingCart


def main():
    # Create two separate ShoppingCart instances
    cart_a = ShoppingCart()
    cart_b = ShoppingCart()

    # Add different items to each cart
    cart_a.add_item("Laptop", 120000, 1)
    cart_a.add_item("Mouse", 2500, 2)

    cart_b.add_item("Notebook", 300, 3)
    cart_b.add_item("Pen", 100, 5)

    # Verify independent totals
    print(f"Cart A total: Rs. {cart_a.calculate_total()}")  # 125000
    print(f"Cart B total: Rs. {cart_b.calculate_total()}")  # 1400

    # Test extension: removing from cart_a should NOT affect cart_b
    cart_a.remove_item("Mouse")
    print(f"Cart A total after removing Mouse: Rs. {cart_a.calculate_total()}")  # 120000
    print(f"Cart B total (unchanged): Rs. {cart_b.calculate_total()}")           # 1400


if __name__ == "__main__":
    main()