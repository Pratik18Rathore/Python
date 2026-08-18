menu = {"pizza": 3.23,
        "Chocolate": 0.22,
        "Milk": 3,
        "Chips": 1.09,
        "Mintchoco": 2.99,
        "Bar": 0.99}
cart = []
total = 0

print("---------Menu---------")
for key, value in menu.items():
    print(f"{key:10}: {value:.2f}")
print("----------XXX---------")    
        
while True:
    food = input("Select an item (q to Quit): ").lower()


    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)  

for food in cart:
    total += menu.get(food)
    print(food, end=" ")         
print()
print(f"Total is: {total:.2f}")       
        