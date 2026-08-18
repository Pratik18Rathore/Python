#name = input("Email Urself: ")
phone_no = input("Enter no: ")

# result = len(name)
# result = name.find(" ") #here u can write if you want to know the string "b or P or anything", .rfind stands for "right", meaning it scans the string from right to left.
# result = name.rfind(" ")
# name = name.capitalize()
# name = name.upper()
# name = name.lower()
# result = name.isdigit()   return true only if it have digit otherwise false.
# result = name.isalpha()   return true only if it have alphabates otherwise false. but use word without space otherwise it will show false..

result = phone_no.count("-")
phone_no = phone_no.replace("-", " ")

print(phone_no)

# EXERCISE: validate user input , no more than 12 char, not contai space, not contain digits..

username = input("Enter it: ")

if len(username) > 12:
    print("more than 12 char")
elif not username.find(" ") == -1:
    print("No space")   
elif not username.isalpha():
    print("not no.")     
else:
    print("welcome {username}")    