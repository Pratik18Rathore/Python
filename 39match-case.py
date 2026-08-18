# Match-case statement (switch): An alternative to using many 'elif' statements, Executes some code if a value matches a 'case' , Benefits: cleaner and syntax is more readable..

def weekday(day):
    if day == 1:
        return "Its Sunday"
    elif day == 2:
        return "Its Monday"
    elif day == 3:
            return "Its Tuesday"
    elif day == 4:
                    return "Its Thursday"
    elif day == 5:
            return "Its Friday"
    elif day == 6:
            return "Its Satday"
    else:
        return "Not a valid day"
print(weekday(1))     

# instead of this u can simply use match case
def weekday(day):
    match day:
        case 1:
            return "Its Sunday"
        case 2:
            return "Its Monday"
        case 3:
            return "Its Tuesday"
        case 4:
            return "Its Thursday"
        case 5:
            return "Its Friday"
        case 6:
            return "Its Satday"
        case _:
            return "Not a valid day"
print(weekday(5))    

print("------------------------------------------------------------------------------------------")

def ooo(days):
     match days:
          case "Sat" | "Sun":
               return True
          case "Mon" | "Tues" | "Wed" | "Thus" | "Fri":
               return False
          case _:
               return False
print(ooo("Fri"))          