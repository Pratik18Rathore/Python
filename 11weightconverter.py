weight = float(input("Enter your Weight: "))
unit = input("kiloG or Pound? (K or L):")
if unit == "K":
    weight = weight * 2.205
elif unit == "L":
    weight = weight / 2.205
else:
    print(f"{unit} was not valid")

print(f"ur weight is: {weight}")