from stock import items, find_item
def show_items(items: list,) -> None:
    for item in items:
        print(f"{item['name']}: {item['price']} NIS, {item['amount']} left")


def name_and_amount(items:dict, name) -> None:
    item = find_item(name)
    print(f"{item['name']}: {item['amount']} left")
    