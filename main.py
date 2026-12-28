import display
import orders
import stock
def show_menu() -> None:
    print()
    print("1. Show items")
    print("2. New order")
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
        elif choice == "0":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()