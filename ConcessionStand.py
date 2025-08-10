menu = {
    "pizza" : 3.00,
    "nachos" : 4.50,
    "popcorn" : 6.00,
    "fries" : 2.50,
    "chips" : 1.75,
    "pretzel" : 3.50,
    "soda" : 2.00,
    "lemonade" : 2.25
}

cart = []
total = 0

print("------------ MENU ------------")
for key, value in menu.items():
    print(f"{key:23}: ${value:.2f}")
print("------------------------------")

while True:
    food = input("Select and item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
    else:
        print(f"{food} is not is the menu!")


print("--------- YOUR ORDER ---------")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Your total: ${total}")