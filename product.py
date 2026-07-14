class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        print(f"Product: {self.name} - Price: {self.price:.2f}, Quantity: {self.quantity}")
    
    def update_quantity(self, new_quantity, amount):
        new_quantity = self.quantity + amount
        if new_quantity < 0:
            print("Quantity cannot be negative.")
            return
        self.quantity = new_quantity
        print(f"Updated quantity of {self.name} to: {new_quantity}")

    