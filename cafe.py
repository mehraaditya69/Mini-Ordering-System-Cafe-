menu = {
    'pasta': 40,
    'pizza': 50,
    'burger': 60,
    'salad': 70,
    'coffee': 90,
    'pepsi' : 30,
    'tea': 30
    
}

print("Welcome to MeU Cafe")
print("\n----- MENU -----")

for item, price in menu.items():
    print(f"{item.capitalize()}: Rs. {price}")

order_total = 0
ordered_items = []

while True:
    item = input("\nWhat would you like to order? ").lower()

    if item in menu:
        order_total += menu[item]
        ordered_items.append(item)

        print(f"{item.capitalize()} has been added to your order.")

    else:
        print(f"Sorry, {item} is not available.")

    another_order = input(
        "Would you like to add another item? (Yes/No): "
    ).lower()

    if another_order != "yes":
        break

print("\n----- ORDER SUMMARY -----")

for item in ordered_items:
    print(f"{item.capitalize()}: Rs. {menu[item]}")

print(f"\nTotal amount to pay: Rs. {order_total}")
print("Thank you for visiting MeU Cafe!")
