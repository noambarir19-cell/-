import display
import orders
import stock
from display  import print_order
def show_menu() -> None:
    print()
    print("1. Show items")
    print("2. New order")
    print("3. Show receipt")
    print("5. Cancel last order")

    print("0. Exit")
def main() -> None:
    while True:
        show_menu()
        choice = input("Choose: ")
        if choice == "1":
            display.show_items(stock.items)
        elif choice == "2":
            name = input("Item: ")
            count = int(input("How many? "))
            if orders.add_order(name, count):
                print("Order added")
            else:
                print("Order failed")
        elif choice == "3":
            print_order(orders.order_list)


        elif choice == "5":
            if not orders.order_list:
                print("No orders to cancel")
            else:
                last_o = orders.cancel_order()
                print(f"Canceled: {last_o["name"]} x {last_o["count"]}")

        elif choice == "0":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()
