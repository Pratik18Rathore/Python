# input() = A function that prompts the user to enter data . Return the entered data as a string.  

input("Hii😘") 
#lets asign it a variable...
name= input("What's your name? ")
age= input("What's your age?")
#now we want to + 1 in age but we cannot do just by writting like age = age + 1 it will show error because input function returns data as a string not as int so we will use typecasting in it and change it to int.
age= int(age)
# instead of writing like age= int(age) we can optimise the code by just typecasting in the input itself like age= int(input("What's your age?"))
age= age + 1
print(f"hello {name}")
print(f"No , you are {age} years old..")