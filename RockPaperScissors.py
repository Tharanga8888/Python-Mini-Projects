import random


options = ("rock", "paper", "scissors")
player = None
computer = random.choice(options)
games = 3
cwins = 0
pwins = 0


while pwins < games and cwins < games:
    while player not in options:
        print()
        player = input("Enter a choice (rock, paper, scissors): ")
        print()

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    if player == computer:
        print("It is a tie!")
    elif player == "rock" and computer == "paper":
        print("LOSE!!")
        cwins += 1
    elif player == "rock" and computer == "scissors":
        print("WINN!!")
        pwins += 1
    elif player == "paper" and computer == "rock":
        print("WINN!!")
        pwins += 1
    elif player == "paper" and computer == "scissors":
        print("LOSE!!")
        cwins += 1
    elif player == "scissors" and computer == "rock":
        print("LOSE!!")
        cwins += 1
    else:
        print("WINN!!")
        pwins += 1
    
    print(f"Scores -> Player : {pwins} -- Computer : {cwins}")
    player = None


print()
if pwins == games:
    print(f"Congrats!! You won the game by {pwins}-{cwins}.")
else:
    print(f"Well Try!! You defeated the game by {cwins}-{pwins}.")