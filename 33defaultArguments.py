# default arguments = A default value for certain parameters, defaults is used when that argument is omitted, make ur fnx more flexible reduces # of arguments 
#                     1. positional 
#                     2. Default
#                     3. keyword 
#                     4. arbitary
def net_price(list_price, discount=0, tax=0.05):
    return list_price * (1 - discount) * (1 + tax)

# print(net_price(500))
# print(net_price(500, 0.1))
# print(net_price(500, 0.1, 0))


import time

def count(end, start=0):
    for x in range(start, end+1):
        print(x)
        time.sleep(1)
    print("done")

count(10)        