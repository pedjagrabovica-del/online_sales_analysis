import random
from product_manager import ProductManager
from product import Product
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Laptop", 1200, 5))
manager.add_product(Product("Smartphone", 800, 10))
manager.add_product(Product("Tablet", 300, 20))
manager.add_product(Product("Headphones", 150, 30))

manager.display_all_products()
print(f"Total inventory value: {manager.total_inventory_value()}")

cart = Cart()

random_products = random.sample(manager.products, 3)
for product in random_products:
    cart.add_to_cart(product)

print()
cart.display_cart_content()
print(f"\nTotal in cart: {cart.calculate_total():.2f}") 