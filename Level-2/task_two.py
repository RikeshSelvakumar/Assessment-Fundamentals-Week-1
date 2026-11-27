"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []

#####
#
# COPY YOUR CODE FROM LEVEL 1 BELOW
#
#####


def add_to_basket(item: dict) -> list:
    basket.append(item)
    return basket


def price_formatter(price: int) -> float:
    return f"{price:.2f}"


def item_quantity(basket: list) -> list:
    new_basket = []
    seen = {}
    for item in basket:
        key = (item["name"], item["price"])
        if key in seen:
            seen[key]["quantity"] += 1
        else:
            new_item = {**item, "quantity": 1}
            seen[key] = new_item
            new_basket.append(new_item)
    return new_basket


def generate_receipt(basket: list) -> str:
    if basket == []:
        return "Basket is empty"
    total = 0
    receipt = ""
    updated_basket = item_quantity(basket)
    for item in updated_basket:
        name = item["name"]
        quantity = item["quantity"]
        item_price_total = item["price"] * quantity
        total += item_price_total
        if item["price"] == 0:
            receipt += f"{name} - Free\n"
        else:
            price_formatted = price_formatter(item_price_total)
            receipt += f"{name} x {quantity} - £{price_formatted}\n"
    receipt += f"Total: £{price_formatter(total)}"
    return receipt  # return the receipt string


#####
#
# COPY YOUR CODE FROM LEVEL 1 ABOVE
#
#####
if __name__ == "__main__":
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Bread",
        "price": 1.80
    })
    add_to_basket({
        "name": "Milk",
        "price": 0.80
    })
    add_to_basket({
        "name": "Butter",
        "price": 1.20
    })
    # "Apple x 1 - £0.50\nBanana x 1 - £0.70\nApple x 1 - £1.00\nTotal: £2.20"
    print(generate_receipt(basket))
