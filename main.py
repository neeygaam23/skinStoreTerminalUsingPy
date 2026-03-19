"""
WeCare Skin Care Product Sale System

Author: Nigam Niroula
Description: main.py is the main entry point of sale system.
It handles handles the entire operation of the program
This system loads data from a file, processes sale, updates stock and generate sales and restock invoice"""


from read import read_products_file #importing functions 
from write import write_products_file, create_sales_invoice, create_restock_invoice #importing functions 
from operation import display_products, process_sale, process_restock,get_valid_input, get_product_selection, get_quantity #importing functions 


def main():
    """ main function to operate the wecare skin sale system"""
    print("=== WeCare Skin Care Product Sale System ===")
    
    products = read_products_file()
    
    while True:
        print("\n=== MAIN MENU ===")
        print("1. View Products")
        print("2. Sell Products")
        print("3. Restock Products")
        print("4. Exit")
        
        choice = get_valid_input(
            "Enter your choice (1-4): ",
            int,
            lambda x: 1 <= x <= 4,
            "Please enter a number between 1 and 4."
        )
        
        if choice == 1:
            display_products(products)
            
        elif choice == 2:
            customer_name = get_valid_input("Enter customer name: ")
            
            sales_items = []
            while True:
                product_id = get_product_selection(products)
                
                if products[product_id]["stock"] <= 0:
                    print("This product is out of stock.")
                    continue
                
                quantity = get_quantity(products[product_id]["stock"])
                
                sales_items.append({
                    "product_id": product_id,
                    "quantity": quantity
                })
                
                add_more = get_valid_input(
                    "Add more products? (y/n): ",
                    str,
                    lambda x: x.lower() in ['y', 'n', 'yes', 'no'],
                    "Please enter 'y' or 'n'."
                )
                
                if add_more.lower() in ['n', 'no']:
                    break
            
            products = process_sale(products, sales_items)
            create_sales_invoice(customer_name, sales_items, products)
            write_products_file(products)
            print("Sale completed successfully!")
            
        elif choice == 3:
            supplier_name = get_valid_input("Enter supplier name: ")
            
            restock_items = []
            while True:
                product_id = get_product_selection(products)
                quantity = get_quantity()
                
                update_price = get_valid_input(
                    "Update cost price? (y/n): ",
                    str,
                    lambda x: x.lower() in ['y', 'n', 'yes', 'no'],
                    "Please enter 'y' or 'n'."
                )
                
                new_cost_price = None
                if update_price.lower() in ['y', 'yes']:
                    new_cost_price = get_valid_input(
                        "Enter new cost price: ",
                        float,
                        lambda x: x > 0,
                        "Please enter a positive number."
                    )
                
                restock_item = {
                    "product_id": product_id,
                    "quantity": quantity
                }
                
                if new_cost_price is not None:
                    restock_item["new_cost_price"] = new_cost_price
                
                restock_items.append(restock_item)
                
                add_more = get_valid_input(
                    "Add more products? (y/n): ",
                    str,
                    lambda x: x.lower() in ['y', 'n', 'yes', 'no'],
                    "Please enter 'y' or 'n'."
                )
                
                if add_more.lower() in ['n', 'no']:
                    break
            
            products = process_restock(products, restock_items)
            create_restock_invoice(supplier_name, restock_items, products)
            write_products_file(products)
            print("Restock completed successfully!")
            
        elif choice == 4:
            print("Thank you for using WeCare Skin Care Product Sale System!")
            break

if __name__ == "__main__":
    main()
