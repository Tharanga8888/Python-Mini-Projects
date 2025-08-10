questions = ("How many fingers in a one hand?",
             "What is the favourite sport in the world?",
             "Who won the last (2024) T-20 cricket world cup?",
             "How many bones in the human body?",
             "How many sides in rectangle?")

options = (("A. 11", "B. 1","C. 6", "D. 5"), 
           ("A. Cricket", "B. Football","C. Rugby", "D. Tennis"), 
           ("A. India", "B. West Indies","C. New Zeland", "D. Sri Lanka"), 
           ("A. 116", "B. 117","C. 118", "D. 119"), 
           ("A. 8", "B. 6","C. 4", "D. 2"))

answers = ("D", "B", "A", "C", "C")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("------------------------------------------------")
    print(question)

    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!!")
    else:
        print("INCORRECT!!")
        print(f"{answers[question_num]} is the correct answer.")

    question_num += 1

print("-------------------------------------------------")
print("-------------------------------------------------")
print("-------------------  RESULTS  -------------------")
print("-------------------------------------------------")
print("-------------------------------------------------")
print(f"Your Score: {score}\nGood TRY!")
print("-------------------------------------------------")
print("-------------------------------------------------")
print("ANSWERS: ", end="")
for answer in answers:
    print(answer, end=" ")
print()
print("GUESSES: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()
print("-------------------------------------------------")
print("-------------------------------------------------")