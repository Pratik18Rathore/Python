# keywords arguments = an arguments preceded by an identifier, helps with readability, order of arguments doesnt matter.
#                     1. positional 
#                     2. Default
#                     3. keyword 
#                     4. arbitary                      
def hello(greeting, title, first, last):
    print(f"{greeting} {title}{first} {last}")

hello("hello", title="Miss.", first="Mia", last="PUssy") #u can also add like title or anything infront of our given inpput and in that also position dont matter.   


def getphone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"

phonenum = getphone(country=91, area=997, first=1818, last=9999)

print(phonenum)