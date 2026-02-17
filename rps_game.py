import random
def show_rules():
    print("\n ===== ROCK PAPER SCISSORS GAME =====")
    print("Choose your move:")
    print("1 -> Rock")
    print("2 -> Paper")
    print("3 -> Scissors")
    print("You can also type rock/paper/scissors")
    print("---------------------------------------")
def get_user_choice():
    user_input = input("\n Enter your choice: ").lower()
    if user_input == "1":
        return "rock"
    elif user_input == "2":
        return "paper"
    elif user_input == "3":
        return "scissors"
    elif user_input in ["rock", "paper", "scissors"]:
        return user_input
    else:
        return None
def decide_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"
user_score = 0
computer_score = 0
round_number = 0
print("Welcome to the Rock Paper Scissors Game ")
while True:
    show_rules()
    user_choice = get_user_choice()
    if user_choice is None:
        print(" Invalid choice! Please enter 1,2,3 or rock/paper/scissors.")
        continue
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)
    round_number += 1
    print(f"\n Round {round_number}")
    print("You chose:", user_choice.capitalize())
    print("Computer chose:", computer_choice.capitalize())
    result = decide_winner(user_choice, computer_choice)
    if result == "tie":
        print(" It's a Tie!")
    elif result == "user":
        print(" Congratulations! You Win this round!")
        user_score += 1
    else:
        print(" Computer Wins this round!")
        computer_score += 1
    print("\n Score Board")
    print("Your Score:", user_score)
    print("Computer Score:", computer_score)
    print("---------------------------------------")
    again = input(" Do you want to play another round? (yes/no): ").lower()
    if again != "y":
        break
print("\n ===== GAME OVER =====")
print("Final Score -> You:", user_score, "| Computer:", computer_score)
if user_score > computer_score:
    print(" You are the Overall Winner!")
elif computer_score > user_score:
    print(" Computer is the Overall Winner!")
else:
    print(" The game ended in a Draw!")
print("Thanks for playing ")
