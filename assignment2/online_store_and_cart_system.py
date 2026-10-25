from abc import ABC, abstractmethod

# 1. INHERITANCE & POLYMORPHISM: Products


class Product(ABC):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_cost(self) -> float:
        pass

class DigitalProduct(Product):
    def __init__(self, name: str, price: float, file_size_mb: float):
        super().__init__(name, price)
        self.file_size_mb = file_size_mb

    def calculate_cost(self) -> float:
        return self.price


class PhysicalProduct(Product):
    def __init__(self, name: str, price: float, weight_kg: float):
        super().__init__(name, price)
        self.weight_kg = weight_kg

    def calculate_cost(self) -> float:
        # Base price + shipping fee based on weight ($5 per kg)
        shipping_cost = self.weight_kg * 5.0
        return self.price + shipping_cost


# 2. INHERITANCE & POLYMORPHISM: Payments

class PaymentMethod(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        pass


class CreditCardPayment(PaymentMethod):
    def __init__(self, card_number: str):
        self.card_number = card_number

    def process_payment(self, amount: float) -> bool:
        print(f"[Processing] Charging ${amount:.2f} to Credit Card ending in {self.card_number[-4:]}...")
        return True


class CashOnDeliveryPayment(PaymentMethod):
    def __init__(self, recipient_name: str):
        self.recipient_name = recipient_name

    def process_payment(self, amount: float) -> bool:
        print(f"[Processing] Arranging Cash on Delivery for {self.recipient_name} amounting to ${amount:.2f}...")
        return True


# 3. COMPOSITION: Order & Checkout System

class Order:
    def __init__(self):
        self.products: list[Product] = []

    def add_product(self, product: Product):
        self.products.append(product)

    def calculate_total(self) -> float:
        total = 0.0
        for product in self.products:
            total += product.calculate_cost()
        return total


class CheckoutSystem:
    def __init__(self, order: Order, payment_method: PaymentMethod):
        self.order = order
        self.payment_method = payment_method

    def complete_checkout(self):
        total_amount = self.order.calculate_total()
        print("\n--- Starting Checkout Process ---")
        print(f"Total Order Amount (including shipping/fees): ${total_amount:.2f}")

        # Invoke payment method polymorphically
        success = self.payment_method.process_payment(total_amount)
        if success:
            print("Status: Checkout Successful! Thank you for your purchase.\n")
        else:
            print("Status: Payment Failed. Please try again.\n")


# 4. DEMONSTRATION / SAMPLE EXECUTION
if __name__ == "__main__":
    print("=== Online Shopping and Payment Processing System ===")

    # Create sample products (Physical and Digital)
    keyboard = PhysicalProduct(name="Mechanical Keyboard", price=75.0, weight_kg=1.2)
    ebook = DigitalProduct(name="Python Masterclass E-Book", price=25.0, file_size_mb=15.4)

    # Create an order and add multiple products (Composition)
    customer_order = Order()
    customer_order.add_product(keyboard)
    customer_order.add_product(ebook)

    print(f"\nOrder Details:")
    print(f"- {keyboard.name}: Base ${keyboard.price}, Final (with shipping): ${keyboard.calculate_cost():.2f}")
    print(f"- {ebook.name}: Base ${ebook.price}, Final: ${ebook.calculate_cost():.2f}")

    #  Test Case 1: Checkout using Credit Card
    cc_payment = CreditCardPayment(card_number="1234-5678-9876-5432")
    checkout_1 = CheckoutSystem(order=customer_order, payment_method=cc_payment)
    checkout_1.complete_checkout()

    #  Test Case 2: Checkout using Cash on Delivery
    cod_payment = CashOnDeliveryPayment(recipient_name="Ali Khan")
    checkout_2 = CheckoutSystem(order=customer_order, payment_method=cod_payment)
    checkout_2.complete_checkout()