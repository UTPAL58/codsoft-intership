import random

def play():
    choices = ["rock", "paper", "scissors"]
    while True:
        user = input("Choose rock/paper/scissors or 'quit': ").lower()
        if user == "quit": break
        comp = random.choice(choices)
        print(f"Computer: {comp}")
        if user == comp:
            print("Draw!")
        elif (user == "rock" and comp == "scissors") or \
             (user == "paper" and comp == "rock") or \
             (user == "scissors" and comp == "paper"):
            print("You win!")
        else:
            print("Computer wins!")

play()