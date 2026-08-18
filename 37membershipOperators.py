# Membership Operators = Used to test whether a value or variable is found in a sequence
#                       (sring, list, tuple, set, dictionary)
#                       1. in
#                       2. not in      

word = "Banana"

letter = input("Guess a letter: ")

if letter in word:
    print(f"There is {letter}")
else:
    print(f"{letter} is not there.....")    

# u can also use not in just change if else print statement
# letter = input("Guess a letter: ")
#if letter in word:
#    print(f"There is {letter}")
#else:
#    print(f"{letter} is not there.....")      

students = {"Naruto", "Madara", "Goku"}

student = input("Enter the name: ")

if student in students:
    print(f"{student} is a student")
else:
    print(f"{student} was not found...")    

email = "Abcd@gmail.com"

if "@" in email and "." in email:
    print("valid email")
else:
    print("Invalid email")    