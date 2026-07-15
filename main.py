import random
from product_manager import ProductManager
from product import Product
from cart import Cart

manager = ProductManager()

manager.add_product(Product("Desk", 1200, 14))
manager.add_product(Product("Monitor", 800, 15))
manager.add_product(Product("Keyboard", 300, 21))
manager.add_product(Product("Mouse", 150, 10))


cart = Cart()

random_products = random.sample(manager.products, 3)
for product in random_products:
    cart.add_to_cart(product)

print()
cart.display_cart_content()
print(f"\nTotal in cart: {cart.calculate_total():.2f}") 