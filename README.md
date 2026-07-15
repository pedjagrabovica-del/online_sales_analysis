# online_sales_analysis
How to effectively manage sales

Project contains 3 classes:

Product (product.py): 
It represents one product.
    Attributes: name, price, quantity.
    Methods:
        display_info() – prints information about the product.
        update_quantity(amount) – updates (increase/decrease) the product quantity.

   
ProductManager (product_manager.py):
Manages a collection of all available products.
    Attributes: products – list of all products.
    Methods:
        add_product(product) – adds a product to the list.
        display_all_products() – displays all products.
        total_inventory_value() – returns the total value of the entire inventory.
        product_removal(name) – removes a product from the list based on name.


Cart (cart.py):
Represents the customer's shopping cart.
    Attributes: cart_items – list of products in the cart.
    Methods:
        add_to_cart(product) – adds a product to the cart.
        calculate_total() – calculates the total amount to be charged.
        display_cart_content() – displays the contents of the cart.


App launch
    The file main.py demonstrates the use of all the classes: it creates several products via the ProductManager, adds three randomly selected products to the Cart, and prints the contents of the cart with the total amount to be charged.


Confidential information note:
    The config.json file (API keys, database connection) and all screenshots (screenshots/, *.png, *.jpg) are intentionally comitted from versioning via the .gitignore file.