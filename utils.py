def draw_title(t):
    print("-" * 50)
    print(t)
    print("-" * 50)


def draw_line():
    print("-" * 50)


def find_product(products, product_id):
    """Find product by id"""
    search_id = product_id.strip().upper()
    for p in products:
        if p["product_id"].upper() == search_id:
            return p
    return None


def print_table(headers, rows):
    """Print a simple table with headers and rows lined up neatly"""
    if len(rows) == 0:
        print("No records found")
        return

    widths = []
    for h in headers:
        widths.append(len(h))

    for row in rows:
        for i in range(len(row)):
            value_length = len(str(row[i]))
            if value_length > widths[i]:
                widths[i] = value_length

    header_line = "  "
    for i in range(len(headers)):
        header_line = header_line + headers[i].ljust(widths[i]) + "  "
    print(header_line)
    print("  " + "-" * (len(header_line) - 2))

    for row in rows:
        line = "  "
        for i in range(len(row)):
            line = line + str(row[i]).ljust(widths[i]) + "  "
        print(line)
