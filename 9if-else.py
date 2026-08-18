# if , do some code if condition is true or do something else

age= int(input("Enter your age:"))
if age <= 18:
    print("U joined the hub")
elif age > 25:
   print("Expired")
else:
    print("Just grow up my boi")


# we use == for to check response like yes or no , t/f like that
response = input("Would you like food? (Y/N): ")
if response == "Y":
    print("Have some food!")
elif response == "N":
    print("Fcuk")
else:
    print("Buy then")


# lets use it for booliean tooo...
online = "True"
if online:
    print("Welcomeback")
elif "False":
    print("User offline")
else:
    print("NO User found")