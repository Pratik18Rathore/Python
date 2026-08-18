foods = []
prices = []
total = 0

while True:
    food = input("Enter food to buy (q to Quit): ")
    if food.lower() == "q":
        break
    else:
        price = input(f"Enter the price of a {food}: $")
        foods.append(food)
        prices.append(price)
print("-----Your cart------")

for food in foods:
    print(food, end="  ")
for price in prices:
    total += price

print()    
print(f"Your total is: ${total} ")       