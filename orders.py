import stock

order_list = []

def add_order(name: str, count: int) -> bool:
    item = stock.find_item(name)
    if item is None or not stock.take_from_stock(item["name"], count):
        return False
    order_list.append({"name": item["name"], "count": count})
    return True

def sum_orders(order_list: list[dict]):
    total = 0
    for order in order_list:
        item = stock.find_item(order["name"])
        total += item["price"] * order["count"]
    return total

def cancel_order():
    if not order_list:
        return None
    last_order = order_list.pop()
    stock.add_amount(last_order["name"], last_order["count"])
    return last_order
