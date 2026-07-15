import random
from product_manager import ProductManager
from product import Product

manager = ProductManager()

manager.add_product(Product("Desk", 1200, 14))
manager.add_product(Product("Monitor", 800, 15))
manager.add_product(Product("Keyboard", 300, 21))
manager.add_product(Product("Mouse", 150, 10))


