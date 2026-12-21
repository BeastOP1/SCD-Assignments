class ShoppingCart:
    "Represents a shopping cart that stores items and calculates their total."

    def __init__(self):
        # Instance attribute initialized inside __init__ so each cart
        # gets its own independent list (avoids shared-state bugs).
        # Leading underscore signals intended internal use (encapsulation).
        self._items = []

    def add_item(self, name, price, quantity=1):
        "Adds a product with its price and quantity to this cart."
        if price < 0 or quantity <= 0:
            raise ValueError("Price cannot be negative and quantity must be greater than zero.")

        self._items.append({
            "name": name,
            "price": price,
            "quantity": quantity,
        })

    def remove_item(self, name):
        "Removes the first matching item by name (extension)."
        for item in self._items:
            if item["name"].lower() == name.lower():
                self._items.remove(item)
                return True
        return False

    def calculate_total(self):
        "Returns the total cost of all items in this cart."
        return sum(item["price"] * item["quantity"] for item in self._items)