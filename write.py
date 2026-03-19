"""
write.py contains functions to write data to files and to generate invoice.

Author: Nigam Niroula
Description: write.py contains code to write data to files.
It includes functions to generate invoices for sales and restock.
Write.py is backbone of the system as it performs the writing operation.

"""


from datetime import datetime

def write_products_file(products):
    """code to write products to file"""

    with open("products.txt", "w") as file:
        for p in products:
            line = f"{p['name']}, {p['brand']}, {p['stock']}, {p['cost_price']}, {p['origin']}\n"
            file.write(line)

def generate_invoice_filename(prefix, name):
    time = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"{prefix}_{name}_{time}.txt"

def create_sales_invoice(customer, sales_items, products):
    """code to generate sales invoices"""
    file_name = generate_invoice_filename("invoice", customer)
    today = datetime.now().strftime("%Y-%m-%d")
    total = 0

    with open(file_name, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("WeCare - Sales Invoice\n")
        f.write("=" * 50 + "\n")
        f.write(f"Customer Name: {customer}\n")
        f.write(f"Date: {today}\n")
        f.write("-" * 50 + "\n")
        f.write("Product | Brand | Quantity | Free | Price | Amount\n")
        f.write("-" * 50 + "\n")

        for item in sales_items:
            pid = item["product_id"]
            qty = item["quantity"]
            product = products[pid]
            price = product["cost_price"] * 3
            free = qty // 3
            paid = qty - free
            amt = paid * price
            total += amt

            f.write(f"{product['name']} | {product['brand']} | {qty} | {free} | {price:.2f} | {amt:.2f}\n")

        f.write("-" * 50 + "\n")
        f.write(f"Total Amount: Rs. {total:.2f}\n")
        f.write("=" * 50 + "\n")
        f.write("Thank you for shopping with WeCare!\n")

    print(f"Invoice created: {file_name}")
    return file_name

def create_restock_invoice(supplier, restock_items, products):
    """code to generate restock invoices"""
    file_name = generate_invoice_filename("restock", supplier)
    today = datetime.now().strftime("%Y-%m-%d")
    total = 0

    with open(file_name, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("WeCare - Restock Invoice\n")
        f.write("=" * 50 + "\n")
        f.write(f"Supplier Name: {supplier}\n")
        f.write(f"Date: {today}\n")
        f.write("-" * 50 + "\n")
        f.write("Product | Brand | Quantity | Cost Price | Amount\n")
        f.write("-" * 50 + "\n")

        for item in restock_items:
            pid = item["product_id"]
            qty = item["quantity"]
            price = item.get("new_cost_price", products[pid]["cost_price"])
            product = products[pid]
            amt = qty * price
            total += amt

            f.write(f"{product['name']} | {product['brand']} | {qty} | {price:.2f} | {amt:.2f}\n")

        f.write("-" * 50 + "\n")
        f.write(f"Total Amount: Rs. {total:.2f}\n")
        f.write("=" * 50 + "\n")

    print(f"Restock invoice created: {file_name}")  #prints after creating invoice
    return file_name
