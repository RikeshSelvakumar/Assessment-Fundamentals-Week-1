"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def line_separator(receipt_string_raw: str) -> list[str]:
    """Remove all whitespace and return only necessary information as a list of each string line"""
    lines = receipt_string_raw.strip().split("\n")
    return lines


def extract_item_price(line: str) -> str:
    """
    Skip anything thats not the item and price including total
    line is extracted from lines which is a list that looks like
    ["Bread x 2 - £3.60", etc]
    separate this by using split on - £ of the string and assign it to its respective variables
    """
    if line.startswith("Total") or line == "":
        return None, None
    item_x_quantity, price = line.split(" - £")
    price = float(price)
    return item_x_quantity, price


def generate_invoice(receipt_string: str) -> str:
    """
    Extract the parts using extract_item_price 
    Calculate the prices excluding VAT by multiplying it by 0.8 (20% vat)
    Total will be added up as the normal price which has vat already applied
    """
    lines = line_separator(receipt_string)
    invoice = ""
    total_inc_vat = 0
    total_exc_vat = 0
    for line in lines:
        item_x_quantity, price = extract_item_price(line)
        if item_x_quantity is None or price is None:
            continue
        price_exc_vat = price * 0.8
        total_inc_vat += price
        total_exc_vat += price_exc_vat
        invoice += f"{item_x_quantity} - £{price_exc_vat:.2f}\n"
    vat = total_inc_vat * 0.2
    return f"VAT RECEIPT\n\n{invoice}\nTotal: £{total_exc_vat:.2f}\nVAT: £{vat:.2f}\nTotal inc VAT: £{total_inc_vat:.2f}"


# Test output = 'VAT RECEIPT\n\nBread x 2 - £2.88\nMilk x 1 - £0.64\nButter x 1 - £0.96\n\nTotal: £4.48\nVAT: £1.12\nTotal inc VAT: £5.60'
if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))
