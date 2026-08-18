import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print("Holaaaaa")
print(f"Select no. b/w {lowest_num} & {highest_num}")

while is_running:

    guess = input("Enter ur guess: ")

    if guess.isdigit():
        guess = int(guesses)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print("Out of range")
            print(f"Select no. b/w {lowest_num} & {highest_num}")
        elif guess < answer:
            print("Try again!")
        elif guess > answer:
            print("Try again!") 
        else:
            print(f"Correct answer {answer}") 
            print(f"NO of guesses was {guesses}") 
            is_running = False     

    else:
        print("r u crazy")
        print(f"Select no. b/w {lowest_num} & {highest_num}")
