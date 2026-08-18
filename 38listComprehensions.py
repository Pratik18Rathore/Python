# List comprehension = A concise way to create lists in Python, Compact & easier to read than traditional loops, [expression for value in iterable of conditions]
# we have to double the no. from 1 to 10  

doubles = []
for x in range(1, 11):
    doubles.append(x * 2)
print(doubles)    

# u can also write like this..
doubles = [x * 2 for x in range(1, 11)]
triples = [y * 3 for y in range(1, 11)]
squares = [z * z for z in range(1, 11)]
fruits = ["apple", "banana"]
fruit_chart = [fruit[0] for fruit in fruits]
numbers = [1, -2, 3, -4, 5, -6]
positive_nums = [num for num in numbers if num >= 0]
negative_nums = [num for num in numbers if num < 0]
even_nums = [num for num in numbers if num % 2 == 0]
odd_nums = [num for num in numbers if num % 2 == 1]
grades = [61, 32, 54, 87, 99, 23, 15, 60]
passing_grades = [grade for grade in grades if grade >= 60]
print(doubles)
print(triples)
print(squares)
print(fruit_chart)
print(positive_nums)
print(negative_nums)
print(even_nums)
print(odd_nums)
print(passing_grades)