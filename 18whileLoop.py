# While loop = execute some code WHILE some conditions remains true...
name = input("Enter name: ")
age = int(input("Enter age: "))
food = input("Enter a food u like (q to Quit): ")
num = int(input("Enter a # between 1 - 10: "))
while name == "":
    print("U Fool")
    name = input("Enter name: ")
while age < 0:
    print("are u dead")
    age = int(input("Enter age: "))  
while not food == "q":
    print(f"u like {food}")
    food = input("Enter another u food like (q to Quit): ")      
while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = int(input("Enter a # between 1 - 10: "))    
print(f"Hello {name}")
print(f"u are {age} yrs old")
print("Get lost")
print(f"u no. is {num}")