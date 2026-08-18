import random

options = ("rock", "paper", "scissors")
running = True

while running:

    player = None
    computer = random.choice(options)

    while player not in options:
       player = input("Enter r, p, s: ")

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
       print("Tie")
    elif player == "rock" and computer == "scissors":
        print("Win")
    elif player == "paper" and computer == "rock":
        print("Win")  
    elif player == "scissors" and computer == "paper":
        print("Win")              
    else:
        print("lose") 

    if not input("Play again (y/n): ").lower() == "y":
        running = False    

print("Come again!")    

   