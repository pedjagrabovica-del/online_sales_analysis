import random
from product_manager import ProductManager
from product import Product

manager = ProductManager()

manager.add_product(Product("Laptop", 1200, 5))
manager.add_product(Product("Smartphone", 800, 10))
manager.add_product(Product("Tablet", 300, 20))
manager.add_product(Product("Headphones", 150, 30))

manager.display_all_products()
print(f"Total inventory value: {manager.total_inventory_value()}")

