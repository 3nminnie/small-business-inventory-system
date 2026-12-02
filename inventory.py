#=====5.2 Product Management=====


# Find product
def find_product(products, product_id):
    """Find product by id"""
    for p in products:
        if p["product_id"].upper() == product_id.strip().upper():
            return p
    return None


# 1. Add product
def add_product(products):
    """Add new product"""
    print("-" * 50)
    print("Add new product")
    print("-" * 50)

    while True:
        product_id = input("Product ID (Example P006): ").strip().upper()
        if product_id == "":
            print("Error. Product ID cannot be empty.")
            continue
        if find_product(products, product_id) is not None:
            print("Error. Product ID already exists. Please use a different ID.")
            continue
        break

    while True:
        name = input("Product name: ").strip()
        if name == "":
            print("Error. Name cannot be empty.")
            continue
        break

    while True:
        category = input("Category: ").strip()
        if category == "":
            print("Error. Category cannot be empty.")
            continue
        break

    while True:
        try:
            cost_price = float(input("Cost price (RM): ").strip())
            if cost_price <= 0:
                print("Error. Cost price must be more than 0.")
                continue
            break
        except ValueError:
            print("Error. Please type a number. (Example: 20.00)")

    while True:
        try:
            selling_price = float(input("Selling price: ").strip())
            if selling_price < cost_price:
                print("Error. Selling price must not be less than cost price.")
                continue
            break
        except ValueError:
            print("Error. Please type a number. (Example: 40.00)")

    while True:
        try:
            stock = int(input("Starting stock: ").strip())
            if stock < 0:
                print("Error. Stock cannot be less than 0.")
                continue
            break
        except ValueError:
            print("Error. Please type a whole number. (Example: 10)")

    new_product = {
        "product_id":    product_id,
        "name":          name,
        "category":      category,
        "cost_price":    round(cost_price, 2),
        "selling_price": round(selling_price, 2),
        "stock":         stock,
        "units_sold":    0
    }

    products.append(new_product)
    print("Success:", name, "added with ID", product_id, ".")


# 2. Display all product
def display_products(products):
    """Display product"""
    print("-" * 80)
    print("All product")
    print("-" * 80)

    if len(products) == 0:
        print("No products found.")
        return

    print("ID    Name            Category      Cost       Price      Stock  Sold   ")
    print("-" * 80)

    for p in products:
        id_col       = p["product_id"].ljust(5)
        name_col     = p["name"].ljust(15)
        category_col = p["category"].ljust(13)
        cost_col     = ("RM" + str(round(p["cost_price"], 2))).ljust(10)
        price_col    = ("RM" + str(round(p["selling_price"], 2))).ljust(10)
        stock_col    = str(p["stock"]).ljust(6)
        sold_col     = str(p["units_sold"]).ljust(5)

        print(id_col, name_col, category_col, cost_col, price_col, stock_col, sold_col)

    print("-" * 50)
    print("Total products:", len(products))


# 3. Search for a product
def search_product(products):
    """Search product in list"""
    print("-" * 50)
    print("Search product")
    print("-" * 50)

    if len(products) == 0:
        print("No products to search. Please add product first.")
        return

    keyword = input("Enter Product ID, name or category: ").strip().lower()

    if keyword == "":
        print("Error. Please type something to search.")
        return

    results = []
    for p in products:
        if keyword in p["product_id"].lower():
            results.append(p)
        elif keyword in p["name"].lower():
            results.append(p)
        elif keyword in p["category"].lower():
            results.append(p)

    if len(results) == 0:
        print("No products found matching:", keyword, ".")
    else:
        print("Found", len(results), "result(s):")
        print("-" * 60)
        print("ID    Name            Category        Stock")
        print("-" * 60)

        for p in results:
            print(
                p["product_id"].ljust(5),
                p["name"].ljust(15),
                p["category"].ljust(13),
                str(p["stock"]).rjust(5)
            )


# 4. Update product information
def update_product(products):
    """Update product to change the product list details"""
    print("-" * 50)
    print("Update product information")
    print("-" * 50)

    if len(products) == 0:
        print("No products available. Please add product first.")
        return

    product_id = input("Enter Product ID to update: ").strip().upper()
    p = find_product(products, product_id)

    if p is None:
        print("Error. Product ID:", product_id, "not found.")
        return

    print("Updating:", p["name"])
    print("Press enter to keep the current detail.")

    new_name = input("Name [" + p["name"] + "]: ").strip()
    if new_name != "":
        p["name"] = new_name

    new_category = input("Category [" + p["category"] + "]: ").strip()
    if new_category != "":
        p["category"] = new_category

    while True:
        new_cost = input("Cost Price [RM" + str(p["cost_price"]) + "]: ").strip()
        if new_cost == "":
            break
        try:
            value = float(new_cost)
            if value <= 0:
                print("Error. Cost price must be more than 0.")
                continue
            p["cost_price"] = round(value, 2)
            break
        except ValueError:
            print("Error. Please type a number.")

    while True:
        new_price = input("Selling Price [RM" + str(p["selling_price"]) + "]: ").strip()
        if new_price == "":
            if p["selling_price"] < p["cost_price"]:
                print("Error. Current selling price is lower than cost price. Please enter a new selling price.")
                continue
            break
        try:
            value = float(new_price)
            if value <= 0:
                print("Error. Selling price must be more than 0.")
                continue
            if value < p["cost_price"]:
                print("Error. Selling price cannot be lower than cost price.")
                continue
            p["selling_price"] = round(value, 2)
            break
        except ValueError:
            print("Error. Please type a number.")

    while True:
        new_stock = input("Stock [" + str(p["stock"]) + "]: ").strip()
        if new_stock == "":
            break
        try:
            value = int(new_stock)
            if value < 0:
                print("Error. Stock cannot be negative.")
                continue
            p["stock"] = value
            break
        except ValueError:
            print("Error. Please type a whole number.")

    print("Success: Product", product_id, "updated.")


# 5. Delete a product
def delete_product(products):
    """Delete product only after confirmation"""
    print("-" * 50)
    print("Delete product")
    print("-" * 50)

    if len(products) == 0:
        print("No products available. Please add product first.")
        return

    product_id = input("Enter Product ID to delete: ").strip().upper()
    p = find_product(products, product_id)

    if p is None:
        print("Error. Product ID", product_id, "not found.")
        return

    print("Product to delete:")
    print("ID:" + p["product_id"])
    print("Name:" + p["name"])
    print("Category:" + p["category"])
    print("Stock:" + str(p["stock"]))

    confirm_delete = input("Type yes to confirm delete, anything else to cancel: ").strip().upper()

    if confirm_delete == "YES":
        products.remove(p)
        print("Success: Product", product_id, "has been deleted.")
    else:
        print("Cancelled: Product was not deleted.")


# 6.0 Restock a product
def restock_product(products):
    """Restock existing product with a valid positive quantity"""
    print("-" * 50)
    print("Restock product")
    print("-" * 50)

    if len(products) == 0:
        print("No products available. Please add product first.")
        return

    product_id = input("Enter Product ID to restock: ").strip().upper()
    p = find_product(products, product_id)

    if p is None:
        print("Error. Product ID:", product_id, "not found.")
        return

    print("Product:", p["name"])
    print("Current stock:", str(p["stock"]), "units")

    while True:
        try:
            quantity = int(input("How many units to add? ").strip())
            if quantity <= 0:
                print("Error. Add stock must be more than 0.")
                continue
            break
        except ValueError:
            print("Error. Please type a whole number. (Example: 5)")

    old_stock = p["stock"]
    p["stock"] = p["stock"] + quantity

    print("Success: Stock updated for", p["name"])
    print("Before:", str(old_stock), "units")
    print("Added:", str(quantity), "units")
    print("Now:", str(p["stock"]), "units")
