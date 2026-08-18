# Logical Operator = evaluates multiple conditions (or, and, not)
# or= atleast one condition must be true, and= both condition must be true, not= inverts the condition (not false, not true)

temp = 20
is_raining = True

if temp > 35 or temp < 0 or is_raining:
    print("Outdoor event is cancelled")
else:
    print("Its live")


#Now lets check for and
temp = 30
is_sunny = True
if temp >= 28 and is_sunny:
    print("TOO HOT Dammm")
else:
    print("OK lets go")    

#now lets check not
temp = 17
is_sunny = False
if temp >= 28 and is_sunny:
    print("TOO HOT Dammm")
elif temp <= 28 and not is_sunny:
    print("its cloudy")    
else:
    print("OK lets go")  