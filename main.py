# ============================================================
# main.py
# This is the ENTRY POINT of the program.
# Run this file to start SBISS.
#
# WHY IMPORT?
# We wrote functions in OTHER files (inventory.py, sales.py,
# reports.py). To use those functions HERE, we must "import"
# them first - like borrowing tools from another toolbox.
#
# "from inventory import add_product" means:
#   go to inventory.py, find the add_product function,
#   and bring it here so we can use it.
# ============================================================

import json
import os

from inventory import (
    add_product,
    display_products,
    search_product,
    update_product,
    delete_product,
    restock_product
)

from sales import (
    record_sale,
    display_sales_history
)

from reports import generate_reports


# ============================================================
# DATA - shared lists used by every file
# ============================================================

products = [
    {
        "product_id":    "P001",
        "name":          "Wireless Mouse",
        "category":      "Accessories",
        "cost_price":    25.00,
        "selling_price": 65.00,
        "stock":         20,
        "units_sold":    0
    },
    {
        "product_id":    "P002",
        "name":          "Keyboard",
        "category":      "Accessories",
        "cost_price":    40.00,
        "selling_price": 80.00,
        "stock":         15,
        "units_sold":    0
    },
    {
        "product_id":    "P003",
        "name":          "HDMI Cable",
        "category":      "Cables",
        "cost_price":    8.00,
        "selling_price": 20.00,
        "stock":         50,
        "units_sold":    0
    },
    {
        "product_id":    "P004",
        "name":          "Laptop Stand",
        "category":      "Accessories",
        "cost_price":    50.00,
        "selling_price": 100.00,
        "stock":         10,
        "units_sold":    0
    },
    {
        "product_id":    "P005",
        "name":          "SSD 500GB",
        "category":      "Storage",
        "cost_price":    200.00,
        "selling_price": 250.00,
        "stock":         8,
        "units_sold":    0
    }
]

sales = []

PRODUCTS_FILE = "data/products.json"
SALES_FILE    = "data/sales.json"


# ============================================================
# SECTION 5.6 - FILE HANDLING AND DATA PERSISTENCE
# ============================================================

def load_data():
    """Load products and sales from JSON files when the program starts."""
    global products, sales

    # make the data folder if it does not exist yet
    if not os.path.exists("data"):
        os.makedirs("data")

    if os.path.exists(PRODUCTS_FILE):
        try:
            file = open(PRODUCTS_FILE, "r")
            loaded = json.load(file)
            file.close()
            products = loaded
            print("  INFO: Loaded " + str(len(products)) + " product(s) from file.")
        except (json.JSONDecodeError, ValueError):
            print("  WARNING: products.json is damaged. Using the built-in sample list.")
    else:
        print("  INFO: No products.json found yet. Using the built-in sample list.")

    if os.path.exists(SALES_FILE):
        try:
            file = open(SALES_FILE, "r")
            loaded = json.load(file)
            file.close()
            sales = loaded
            print("  INFO: Loaded " + str(len(sales)) + " sale(s) from file.")
        except (json.JSONDecodeError, ValueError):
            print("  WARNING: sales.json is damaged. Starting with an empty sales list.")
            sales = []
    else:
        sales = []
        print("  INFO: No sales.json found yet. Starting fresh.")


def save_data():
    """Save products and sales into JSON files."""
    if not os.path.exists("data"):
        os.makedirs("data")

    try:
        file = open(PRODUCTS_FILE, "w")
        json.dump(products, file, indent=2)
        file.close()

        file = open(SALES_FILE, "w")
        json.dump(sales, file, indent=2)
        file.close()

        print("  SUCCESS: Data saved!")
    except OSError:
        print("  ERROR: Could not save data to file.")


# ============================================================
# SECTION 5.1 - MAIN MENU AND PROGRAM CONTROL
# ============================================================

def display_menu():
    """Display the numbered main menu and return the user's choice."""
    print("=" * 60)
    print("  SMALL BUSINESS INVENTORY AND SALES SYSTEM (SBISS)")
    print("=" * 60)
    print("  1.  Add a new product")
    print("  2.  Display all products")
    print("  3.  Search for a product")
    print("  4.  Update product information")
    print("  5.  Delete a product")
    print("  6.  Restock a product")
    print("  7.  Record a sale")
    print("  8.  Display sales history")
    print("  9.  Generate reports")
    print("  10. Save data")
    print("  11. Exit")
    print("-" * 60)
    choice = input("  Choose an option (1-11): ").strip()
    return choice


# ============================================================
# PROGRAM STARTS HERE
# ============================================================

print("=" * 60)
print("  WELCOME TO SBISS")
print("=" * 60)
print("")

load_data()
print("")

while True:
    print("")
    choice = display_menu()

    if choice == "1":
        add_product(products)
    elif choice == "2":
        display_products(products)
    elif choice == "3":
        search_product(products)
    elif choice == "4":
        update_product(products)
    elif choice == "5":
        delete_product(products)
    elif choice == "6":
        restock_product(products)
    elif choice == "7":
        record_sale(products, sales)
    elif choice == "8":
        display_sales_history(sales)
    elif choice == "9":
        generate_reports(products, sales)
    elif choice == "10":
        save_data()
    elif choice == "11":
        print("")
        print("  Saving data before exit...")
        save_data()
        print("  SUCCESS: Goodbye! See you next time.")
        break
    else:
        print("  ERROR: '" + choice + "' is not valid. Please type a number from 1 to 11.")
