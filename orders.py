import stock 

order_list = []
def add_order(name: str, count: int) -> bool:
    if not stock.take_from_stock(name, count):
        return False
    order_list.append({"name": name, "count": count})
    return True

def sum_orders(order_list:list[dict]):
    sum =0
    for order in order_list:
      item = stock.find_item(order["name"])
      sum += item["price"] * order["count"]
    return sum
   
def cancel_order():
    if not order_list:
        return None
    last_order = order_list.pop()
    stock.add_amount(last_order["name"], last_order["count"])
    return last_order
