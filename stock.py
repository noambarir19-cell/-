items = [
    {"name": "Water", "price": 5, "amount": 10},
    {"name": "Bagel", "price": 9, "amount": 4},
    {"name": "Juice", "price": 7, "amount": 6},
]

def find_item(name: str) -> dict | None:
    for item in items:
        if item["name"].lower == name.lower:
        if item["name"].lower() == name.strip().lower():
            return item
    return None

def take_from_stock(name: str, count: int) -> bool:
    item = find_item(name)
    if item is None or count <= 0 or count > item["amount"]:
        return False
    item["amount"] -= count
    return True

def restock_item(name: str, count: int) -> bool:
    item = find_item(name)
    if not item or count < 1:
        return False
    item["amount"] += count
    return True

def add_amount(name: str, count: int) -> None:
    restock_item(name, count)
