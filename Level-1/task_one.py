
"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
The only variable you are allowed to use in the global scope is the basket below.
"""

basket = []


def add_to_basket(item: dict) -> list:
    basket.append(item)
    return basket


def price_formatter(price: int) -> float:
    return f"{price:.2f}"


def generate_receipt(basket: list) -> str:
    total = 0
    receipt = ""
    for item in basket:
        print(item)
        name = item["name"]
        price = item["price"]
        total += price
        if price == 0:
            receipt += f"{name} - Free\n"
        else:
            price_formatted = price_formatter(price)
            receipt += f"{name} - £{price_formatted}\n"
    if basket == []:
        return "Basket is empty"
    receipt += f"Total: £{price_formatter(total)}"
    return receipt  # return the receipt string


if __name__ == "__main__":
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
    print(generate_receipt(basket))
