import random

# Score Tracking
user_score = 0
computer_score = 0
choices = ["rock", "paper", "scissors"]

print(" Welcome to Rock, Paper, Scissors!")
print("Type 'rock', 'paper', or 'scissors' to play. Type 'exit' to quit the game.\n")

while True:
    # User Input
    user_choice = input("Your move (rock/paper/scissors): ").lower()

    if user_choice == 'exit':
        print("\nThanks for playing!")
        print(f"Final Score :- You: {user_score} | Computer: {computer_score}")
        break

    if user_choice not in choices:
        print("Invalid choice. Please type rock, paper, or scissors.\n")
        continue

    # Computer Selection
    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    # Game Logic
    if user_choice == computer_choice:
        result = "It's a tie! "
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        result = "You win this round! "
        user_score += 1
    else:
        result = "Computer wins this round! "
        computer_score += 1

    # Display Result
    print(result)
    print(f"Current Score :- You: {user_score} | Computer: {computer_score}")
    print("______Next Round_______\n")
