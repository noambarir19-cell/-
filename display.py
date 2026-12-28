from orders import sum_orders
import stock

def show_items(items: list) -> None:
    for item in items:
        print(f"{item['name']}: {item['price']} NIS, {item['amount']} left")

def name_and_amount(items: list, name: str) -> None:
    item = stock.find_item(name)
    print(f"{item['name']}: {item['amount']} left")

def print_order(orders: list[dict]):
    if not orders:
        print("No orders yet")
        return
    for order in orders:

        print (f"{order["name"]}  X  {order["count"]}")
    sum = sum_orders(orders)
    print(f"Total: {sum} NIS")  

        print(f"{order['name']}  X  {order['count']}")
    total = sum_orders(orders)
    print(f"Total: {total} NIS")

