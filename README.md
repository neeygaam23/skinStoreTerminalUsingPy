# WeCare Skin Care Product Sale System

A simple command-line Python project to manage skin care product sales and restocking.

## Overview

This system lets you:
- View available products
- Sell products with a **Buy 3, Get 1 Free** rule
- Restock products and optionally update cost price
- Auto-generate sales and restock invoices as `.txt` files
- Persist product stock and prices in `products.txt`

## Project Structure

- `main.py`: Entry point and menu flow
- `operation.py`: Business logic (display, sale processing, restocking, input validation)
- `read.py`: Reads product data from `products.txt` (creates default file if missing)
- `write.py`: Writes updated products and generates invoice files
- `products.txt`: Product database (plain text)

## Requirements

- Python 3.8+
- No external libraries required

## How To Run

1. Open a terminal in the project folder.
2. Run:

```bash
python main.py
```

## Main Menu

When you run the app, you get these options:

1. View Products
2. Sell Products
3. Restock Products
4. Exit

## Business Rules

### Sales
- Selling price is calculated as:

  `selling_price = cost_price * 3`

- Offer rule:

  For every 3 items bought, 1 item is free.

- Stock deduction on sale:

  `stock_reduction = quantity_bought + free_items`

### Restock
- Adds entered quantity to stock.
- You can optionally update the product cost price during restock.

## Data Format (`products.txt`)

Each line uses this format:

`name, brand, stock, cost_price, origin`

Example:

`Vitamin C Serum, Garnier, 200, 1000.0, France`

## Generated Files

The system creates invoices in the project folder:

- Sales: `invoice_<customer>_<timestamp>.txt`
- Restock: `restock_<supplier>_<timestamp>.txt`

Timestamp format:

`YYYYMMDDHHMMSS`

## Notes

- If `products.txt` is missing, the app auto-creates it with sample products.
- Product IDs shown in the menu are 1-based for user input.
