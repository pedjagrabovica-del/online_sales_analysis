from product import Product

class Cart:
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        self.cart_items.append(product)
        print(f"Added {product.name} to cart.")

    def calculate_total(self):
        return sum(item.price for item in self.cart_items)

    def display_cart_content(self):
        if not self.cart_items:
            print("Cart is empty.")
            return
        for item in self.cart_items:
            item.display_info()
        
