import stock
order_list = []
def add_order(name: str, count: int) -> bool:
    if not stock.take_from_stock(name, count):
        return False
    order_list.append({"name": name, "count": count})
    return True