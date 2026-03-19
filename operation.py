"""
operation.py contains the functions to do operation such as displaying products, processing sales and restock.

Author: Nigam Niroula
Description: operation.py contains the code to do business operation of the system.
such as diplaying products , processing sales(including the buy 3 get 1 free offer) and processing restock."""

def display_products(products):
    """Display function to display products"""
    print("\n=== Available Products ===")
    print("ID | Product Name | Brand | Stock | Price (Rs) | Origin")
    print("-" * 60)
    for i, p in enumerate(products):
        price = p["cost_price"] * 3
        print(f"{i+1} | {p['name']} | {p['brand']} | {p['stock']} | {price:.2f} | {p['origin']}")

def process_sale(products, sales_items):
    """Process sale function to process the sale of products"""
    for item in sales_items:
        pid = item["product_id"]
        qty = item["quantity"]
        free = qty // 3
        total = qty + free
        products[pid]["stock"] -= total
    return products

def process_restock(products, restock_items):
    """Process restock function to process the restock of products"""
    for item in restock_items:
        pid = item["product_id"]
        qty = item["quantity"]
        new_price = item.get("new_cost_price", None)
        products[pid]["stock"] += qty
        if new_price is not None:
            products[pid]["cost_price"] = new_price
    return products

def get_valid_input(prompt, input_type=str, condition=None, error_message=None):
    """Get valid input function to get valid input from user"""
    while True:
        try:
            value = input_type(input(prompt))
            if condition is None or condition(value):
                return value
            else:
                print(error_message if error_message else "Invalid input.") #if the input is not valid, it will print the error message
        except ValueError:
            print(f"Enter a valid {input_type.__name__}.")

def get_product_selection(products):
    """Get product selection from user"""
    if not products:
        print("No products available.")
        return None
    display_products(products)

    def valid(num):
        
        return 1 <= num <= len(products)

    selected = get_valid_input(
        f"Enter product ID (1-{len(products)}): ",
        int,
        valid,
        f"Please enter a number between 1 and {len(products)}."
    ) - 1

    return selected

def get_quantity(max_quantity=None):
    """Get quantity from user """
    def valid(qty):
        if max_quantity is not None:
            return 1 <= qty <= max_quantity
        return qty > 0

    msg = "Enter a positive number" + (f" up to {max_quantity}" if max_quantity else "")

    qty = get_valid_input(
        "Enter quantity: ",
        int,
        valid,
        msg
    )
    return qty
