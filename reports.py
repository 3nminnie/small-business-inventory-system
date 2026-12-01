#reports.py
#=====5.5 Report and Analysis=====

from utils import print_table


def generate_reports(products, sales):
    """Run all the report summaries one after another"""
    print("-"*50)
    print("Summary Reports")
    print("-" * 50)

    inventory_summary(products)
    lowstock_summary(products)
    outofstock_summary(products)
    sales_summary(sales)
    bestselling_summary(products)
    highestvalue_summary(sales)
    category_summary(products, sales)


def inventory_summary(products):
    """Show total products,stock and  cost value"""
    print("\n1. Inventory Summary\n")

    total_products=len(products)
    total_stock=0
    total_cost = 0.0

    for p in products:
        total_stock = total_stock + p["stock"]
        total_cost = total_cost + (p["stock"] * p["cost_price"])

    print("Total products:", total_products)
    print("Total stock units:", total_stock)
    print(f"Total inventory cost value: RM{total_cost:.2f}")


def lowstock_summary(products):
    """Show products with stock below a number the user picks"""
    print("\n2. Low-Stock Summary\n")

    try:
        threshold = int(input("Enter low stock threshold: ").strip())
    except ValueError:
        print("Invalid number. Skipping this report.")
        return

    #low stock items list
    low_stock_items = []

    for p in products:
        if p["stock"] < threshold:
            low_stock_items.append([p["product_id"], p["name"], p["category"], p["stock"]])

    print_table(["ID", "Name", "Category", "Stock"], low_stock_items)


def outofstock_summary(products):
    """Show products that have zero stock left."""
    print("\n3. Out-of-Stock Summary\n")

    #out of stock items list
    out_of_stock_items = []

    for p in products:
        if p["stock"] == 0:
            out_of_stock_items.append([p["product_id"], p["name"], p["category"]])

    print_table(["ID", "Name", "Category"], out_of_stock_items)


def sales_summary(sales):
    """Show total transactions, total revenue and gross profit."""
    print("\n4. Sales and Gross-Profit Summary\n")

    revenue = 0.0
    gross_profit = 0.0

    for s in sales:
        revenue = revenue + s["total"]
        gross_profit = gross_profit + s["gross_profit"]

    print("Completed Transactions:", len(sales))
    print(f"Total Revenue: RM{revenue:.2f}")
    print(f"Gross Profit: RM{gross_profit:.2f}")


def bestselling_summary(products):
    """Find the product (or products) with the highest units sold."""
    print("\n5. Best-Selling Product\n")

    if len(products) == 0:
        print("NO RECORDS FOUND!")
        return

    highest = 0
    for p in products:
        if p["units_sold"] > highest:
            highest = p["units_sold"]

    if highest == 0:
        print("NO RECORDS FOUND!")
        return

    # more than one product can be tied for best seller
    best_selling_items = []
    for p in products:
        if p["units_sold"] == highest:
            best_selling_items.append([p["product_id"], p["name"], p["units_sold"]])

    print_table(["ID", "Product", "Units Sold"], best_selling_items)


def highestvalue_summary(sales):
    """Find the single sale with the highest total amount"""
    print("\n6. Highest-Value Transaction\n")

    if len(sales) == 0:
        print("NO RECORDS FOUND!")
        return

    best_sale = sales[0]
    for s in sales:
        if s["total"] > best_sale["total"]:
            best_sale = s

    row = [[best_sale["sale_id"], best_sale["date"], f"{best_sale['total']:.2f}"]]
    print_table(["Transaction ID", "Date and Time", "Final Total"], row)


def category_summary(products, sales):
    """Show how many products and how much sales value each category"""
    print("\n7. Category Summary\n")

    # remember which category each product ID belongs to
    product_categories = {}
    for p in products:
        product_categories[p["product_id"]] = p["category"]

    categories = {}

    #count products per category
    for p in products:
        cat = p["category"]
        if cat not in categories:
            categories[cat] = {"count": 0, "sales": 0.0}
        categories[cat]["count"] = categories[cat]["count"] + 1

    #add up sales value per category from the sales history
    for s in sales:
        for item in s["items"]:
            if item["product_id"] in product_categories:
                cat = product_categories[item["product_id"]]
            else:
                # product might have been deleted after the sale happened
                cat = "Deleted products"

            if cat not in categories:
                categories[cat] = {"count": 0, "sales": 0.0}

            item_subtotal = item["quantity"] * item["unit_price"]
            categories[cat]["sales"] = categories[cat]["sales"] + item_subtotal

    category_rows = []
    for cat in categories:
        values = categories[cat]
        category_rows.append([cat, values["count"], f"RM{values['sales']:.2f}"])

    print_table(["Category", "Products", "Sales Value"], category_rows)
