import math

# which ever value we need we can just print them but we have to import math and write like math.something 
#print(math.pi)
#print(math.e)

#to use square root fnx we can do👇
#x= 9
#y=7.8
#z= 2.4
#result= math.sqrt(x)
# there is ceil fnx used to roundup no.👇
#result= math.ceil(y)
# there is also floor fnx used to round down the no. 👇
#result= math.floor(z)
#print(result)


# We have to print circumference of radius that is 2*pi*r
radius= float(input('Enter the radius or circle, r: '))
circumference= 2 * math.pi * radius
#print(f"the ans is {circumference}")
#even if u want u can round the no. and by giving how much to like 1 2 or 3
print(f"the ans is {round(circumference, 2)}")

# We have to print area of circle = pi * r^2
r= float(input('Enter the r: '))
#area= math.pi * r**2
area= math.pi * pow(r, 2)
print(f"area is : {area}")

# We have to find underroot a^2 + b^2
a= float(input("Enter the value of a: "))
b= float(input("Enter the value of b: "))
c= math.sqrt(pow(a, 2) + pow(b, 2))
print(f"The ans of c is {round(c, 2)}")