# *args = allow u to pass multiple non key arguments.
# **kwargs = allow u to pass multiple keywords arguments.
#             * unpacking operator
#  1.positional, 2.Default, 3.keyword, 4.arbitary                      

def add(*args):
    total = 0
    for arg in args:
        total += arg
    return total

print(add(1,2,3,4,5))  

#in this we can write anything other than arg but * should be there it matters..
def name(*nam):
    for namm in nam:
        print(namm, end=" ")   

name("dr.", "Mia", "Khalifa")        


def address(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

address(street="18", city="Indore", state="MP", zip="40404")


def order(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')}")
    print(f"{kwargs.get('NO')}")

order("mia", "khaifa", "ordered", "Con-doms",  street="69-Fake taxi", city="manforce", NO="69-6969-69")            