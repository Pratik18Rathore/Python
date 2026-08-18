# dictionary = a collection of {key:value} pairs ordered & changeable, no duplicates.

capitals = {"USA": "Washington D.C.",
            "India": "New Delhi",
            "China": "Beijin"}

# print(dir(capitals))
# print(help(capitals))
# print(capitals.get("India"))

# if capitals.get("Russia"):
#    print("That capital exists")
# else:
#    print("That capital doesn't exist")

#capitals.update({"Germany": "Berlin"})
#capitals.update({"USA": "Detroit"})
#capitals.pop("China")
#capitals.popitem()
#capitals.clear()

#keys = capitals.keys()
#print(keys)

#values = capitals.values()
#for value in capitals.values():
#    print(value)

#items = capitals.items()
for key, value in capitals.items():
    print(f"{key}: {value}")