# Functions = A block of reusable code ,place () after the fnx name to invoke it. 
# return = statement used to end a fnx & send a result back to the caller
def h_b(name, age):
    print(f"Happy bday to {name}")
    print(f"You got {age}yrs old mf {name}")
    print(f"Happy bday to you!!")
    print()

h_b("Bro", 20)    
h_b("mike", 40)


def invoice(username, amt, due_date, OK):
    print(f"Hii {username}, speaking from lenaDena bank")
    print(f"You have taken ${amt} from our bank")
    print(f"& you got {due_date} days to pay the amt")
    print(f"Otherwise, welcome to {OK}")
    print()

invoice("Mike", 200000, 12, "Jail")  
invoice("Mia", 10, 10, "My Home")     


def add(x, y):
    z = x + y
    return z

def substract(x, y):
    z = x - y
    return z

def multiply(x, y):
    z = x * y
    return z

def divide(x, y):
    z = x / y
    return z

print(add(1, 2))
print(substract(5, 2))
print(multiply(4, 5))
print(divide(6, 3))


def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

fullName = create_name("Honey", "Bunny")

print(fullName)