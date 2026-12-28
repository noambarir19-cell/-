def show_items(items: list) -> None:
    for item in items:
        print(f"{item['name']}: {item['price']} NIS, {item['amount']} left")