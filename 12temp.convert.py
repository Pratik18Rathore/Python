import math
Temp = float(input("Enter Temp: "))
unit = input("Ferhenite or Celcius? (f or c):")
if unit == "c":
    Temp = (Temp - 32) * 5/9
    print(f"there u go {Temp}")
elif unit == "f":
    Temp = (Temp * 1.8) + 32
    print(f"there u lost {Temp}")
else:
    print(f"{unit} was not valid")

