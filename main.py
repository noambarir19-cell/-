import display
import orders
import stock
def show_menu() -> None:
    print()
    print("1. Show items")
    print("2. New order")
    print("4. Restock item")
    print("0. Exit")
def ask_item() -> str:
    while True:
        name = input("Item: ")
        if stock.find_item(name):
            return name
        print("Invalid item, try again")
def main() -> None:
    while True:
        show_menu()
        choice = input("Choose: ")
        if choice == "1":
            display.show_items(stock.items)
        elif choice == "2":
            name = ask_item()
            count = int(input("How many? "))
            if orders.add_order(name, count):
                print("Order added")
            else:
                print("Order failed")
        elif choice == "4":
            name = ask_item()
            count = int(input("How many? "))
            if stock.restock_item(name, count):
                display.name_and_amount(stock.items, name)
            else:
                print("Restock failed.")
        elif choice == "0":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()