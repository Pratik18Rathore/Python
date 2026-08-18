questions = ("How many planets are there? : ",
            "Who is the father of Pok? : ",
            "Who among the following was the father of Lord Ram?",
            "What is the name of the divine bow utilized by Lord Rama in the battle of Lanka, which was given to him by Sage Agastya?")

options = (("A. 6","B. 9","C. 8", "D. 7"),
            ("A. India", "B. USA", "C. China", "D. Pakistan"),
              ("A. Janaka", "B. Bharata", "C. Dasharatha", "D. Lakshmana"),
                ("A. Pinaka", "B. Gandiva", "C. Kodanda", "D. Sharanga"))

answer = ("C", "A", "C", "C" )
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-------------------")
    print(question)
    for option in options[question_num]:
        print(option )

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answer[question_num]:
        score += 1
        print("CORRECT!")
        print(f"{answer[question_num]} is the ✅")
    else:
        print("❌")
    question_num += 1        

print("----------------------")  
print("        RESULTS       ")
print("----------------------")

print("answer: ", end="")
for answers in answer:
    print(answers, end=" ")
print()    

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()    

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")