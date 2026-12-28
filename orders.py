import stock 

order_list = []
def add_order(name: str, count: int) -> bool:
    if not stock.take_from_stock(name, count):
        return False
    order_list.append({"name": name, "count": count})
    return True

def sum_orders(order_list:list[dict],items:list[dict]):
    sum =0
    for order in (order_list) :
      item = stock.find_item(order["name"])
      sum += item["price"] * order["count"]
        
    return sum