# variable scope = where a variable is visible and accessible
# scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in

def func1():
    x = 1
    print(x)

def func2():
    x = 2
    print(x)

func1()
func2()        

# for global

def func1():
    print(x)

def func2():
    print(x)

x = 3

func1()
func2()   

# for built-in 
# like here e is built-in

from math import e

def func1():
    print(e)

e = 3 

func1()