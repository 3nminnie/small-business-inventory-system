#sales.py
#Section 5.3 and 5.4-Sales Transaction Processing

from utils import draw_title, draw_line, find_product
from datetime import datetime

DISCOUNT_BANDS = (
    (500, 0.15),
    (200, 0.10),
    (100, 0.05),
    (0, 0.00),
)

TAX_RATE = 0.06


def get_valid_int(prompt):
    """Check product valid or not"""
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("Invalid input. Please enter a whole number (Example: 5)")


def get_valid_float(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("Invalid input. Please enter a number (Example: 12.50)")


def calculate_discount(subtotal):
    """Return the discount amount based on the subtotal"""
    for threshold, rate in DISCOUNT_BANDS:
        if subtotal >= threshold:
            return subtotal * rate
    return 0.0


def calculate_tax(amount):
    """Return the simulated 6% tax applied after discount"""
    return amount * TAX_RATE


def generate_receipt(sale):
    """Display receipt for one completed sale"""
    print("-" * 50)
    print(f"RECEIPT - {sale['sale_id']}")
    print(f"Date: {sale['date']}")
    print("-" * 50)

    for item in sale['items']:
        item_total = item['quantity'] * item['unit_price']
        description = f"{item['product_id']} x {item['quantity']}"
        print(f"{description:<30}{item_total:>12.2f}")

    print("-" * 50)
    print(f"{'Subtotal:':<30}{sale['subtotal']:>12.2f}")
    print(f"{'Discount :':<30}{-sale['discount'] + 0.0:>12.2f}")
    print(f"{'Tax (6% ):':<30}{sale['tax']:>12.2f}")
    print(f"{'TOTAL :':<30}{sale['total']:>12.2f}")
    print("-" * 50)


def record_sale(products, sales_history):
    """Create a sale with products, update stock and units sold."""
    if not products:
        print("No products available. Please add it.")
        return

    print("\n--- start record a new sale (please enter 'done' if finish enter your product) ---")

    cart = []
    while True:
        product_id = input("\n please enter the product ID (or enter 'done' for end): ").strip()

        if product_id.lower() == 'done':
            break

        product = find_product(products, product_id)
        if product is None:
            print("error: invalid product, please enter again.")
            continue

        if product['stock'] <= 0:
            print(f"error: '{product['name']}' stock is 0, can't sale.")
            continue

        while True:
            quantity = get_valid_int(
                f"please enter the quantity of the '{product['name']}' (stock: {product['stock']}): ")
            if quantity < 1:
                print("quantity must be at least 1, please enter again.")
                continue

            if quantity > product['stock']:
                print(f"error: stock not enough! stock only have {product['stock']}.")
                continue

            break

        product['stock'] -= quantity
        product['units_sold'] += quantity

        cart.append({
            'product_id': product['product_id'],
            'quantity': quantity,
            'unit_price': product['selling_price'],
            'unit_cost': product['cost_price']
        })
        print(f"added: {quantity}  '{product['name']}'")

    if not cart:
        print("cart is empty, sale cancel.")
        return

    subtotal = 0.0
    gross_profit = 0.0
    for item in cart:
        subtotal += item['quantity'] * item['unit_price']
        gross_profit += (item['unit_price'] - item['unit_cost']) * item['quantity']

    subtotal = round(subtotal, 2)
    discount = round(calculate_discount(subtotal), 2)
    after_discount = round(subtotal - discount, 2)
    tax = round(calculate_tax(after_discount), 2)
    total = round(after_discount + tax, 2)
    gross_profit = round(gross_profit, 2)

    sale_id = "S" + str(len(sales_history) + 1).zfill(3)

    sale = {
        'sale_id': sale_id,
        'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'items': cart,
        'subtotal': subtotal,
        'discount': discount,
        'tax': tax,
        'total': total,
        'gross_profit': gross_profit
    }

    sales_history.append(sale)

    print("\n sale successful!")
    generate_receipt(sale)


def display_sales_history(sales):
    """Display all completed sales transactions"""
    draw_title("SALES HISTORY")

    if len(sales) == 0:
        print(" No sales recorded yet.")
        return

    for s in sales:
        print(
            s["sale_id"].ljust(6),
            "| Items:", str(len(s["items"])).rjust(2),
            "| Subtotal: RM" + str(s["subtotal"]),
            "| Discount: RM" + str(s["discount"]),
            "| Tax: RM" + str(s["tax"]),
            "| Total: RM" + str(s["total"])
        )

    total_revenue = 0.0
    total_profit = 0.0
    for s in sales:
        total_revenue = total_revenue + s["total"]
        total_profit = total_profit + s["gross_profit"]

    print("-" * 50)
    print("Total sales:", len(sales))
    print(f"Total revenue: RM{total_revenue:.2f}")
    print(f"Total gross profit: RM{total_profit:.2f}")
