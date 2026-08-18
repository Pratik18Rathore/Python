def show_balance(balance):
    print(f"Your balance is ₹{balance:.2f}")

def deposit():
    amount = float(input("Enter an amt. to deposit: "))

    if amount < 0:
        print("U are Poor😭")
        return 0
    else:
        return amount    

def withdraw(balance):
    amount = float(input("Enter amt. to be withdraw: "))

    if amount > balance:
        print("Poverty🤣")
        return 0
    elif amount < 0:
        print("Amt. must be > than 0")
        return 0
    else:
        return amount    

def main():
    balance = 0
    is_running = True

    while is_running:
        print("**********************")
        print("    Banking Program   ")
        print("**********************")
        print("Balance")
        print("Deposite")
        print("Withdraw")
        print("Exit!!")
        print("**********************")

        choice = input("Enter your choice (1 - 4):")

        if choice == '1':
           show_balance(balance)
        elif choice == '2':
            balance += deposit()  
        elif choice == '3':
            balance -= withdraw(balance) 
        elif choice == '4':
            is_running = False
        else:
            print("**********************")
            print("That's not a valid choice")  
            print("**********************")
    print("**********************")
    print("Visit again!")                   
    print("**********************")
    
if __name__=='__main__':
    main()    