import random

def spin_row():
    symbols = ['🍒','🥝','🍅','🍌']

    results = [random.choice(symbols) for _ in range(3)]
    return results

def print_row(row):
    print("*************")
    print(" | ".join(row))
    print("*************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🥝':
            return bet * 4
        elif row[0] == '🍅':
            return bet * 5
        elif row[0] == '🍌':
            return bet * 6
    return 0


def main():
    balance = 100
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
    print("Welcome! The Death Game begin!")
    print("Symbols:🍒🥝🍅🍌")
    print("xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")

    while balance > 0:
        print(f"Current money: R{balance}")

        bet = input("place your bet amt... MF:")

        if not bet.isdigit():
            print("Please enter a valid no.")
            continue

        bet = int(bet)

        if bet > balance:
            print("U are Poor...")
            continue
        if bet <= 0:
            print("Bet must be > than 0")
            continue

        balance -= bet
        row = spin_row()
        print("spinning...\n")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won {payout}")
        else:
            print("U Lost!!!")    
        balance += payout    

        play_again = input("Do spin again? (Y/N): ").upper()

        if play_again != 'Y':
            break
    print("👇👇👇👇👇👇👇👇👇👇👇👇👇👇👇👇👇")
    print(f"Game Over ! Ur Final Balance is {balance}")
    print("👆👆👆👆👆👆👆👆👆👆👆👆👆👆👆👆👆")    

if __name__ == '__main__':
    main()