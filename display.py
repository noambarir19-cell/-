from orders import sum_orders
import stock
def show_items(items: list) -> None:
    for item in items:
        print(f"{item['name']}: {item['price']} NIS, {item['amount']} left")

def print_order (orders:list[dict]):
    if not orders:
        print("No orders yet")
        return
    for order in orders:
        print (f"{order["name"]}  X  {order["count"]}")
    sum = sum_orders(orders,stock.items)

    print(f"Total: {sum} NIS")