import random

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

print("=" * 45)
print("      ROCK PAPER SCISSORS GAME")
print("=" * 45)
print("Instructions:")
print("Type rock, paper, or scissors to play.")
print("Type 'exit' anytime to quit.\n")

while True:
    user_choice = input("Enter your choice: ").lower()

    if user_choice == "exit":
        break

    if user_choice not in choices:
        print("Invalid choice! Please enter rock, paper, or scissors.\n")
        continue

    computer_choice = random.choice(choices)

    print("\nYou chose      :", user_choice)
    print("Computer chose :", computer_choice)

    if user_choice == computer_choice:
        print("Result: It's a Tie!")

    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("Result: You Win!")
        user_score += 1

    else:
        print("Result: Computer Wins!")
        computer_score += 1

    print("\nScore")
    print("You      :", user_score)
    print("Computer :", computer_score)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        break

    print()

print("\n" + "=" * 45)
print("Final Score")
print("You      :", user_score)
print("Computer :", computer_score)

if user_score > computer_score:
    print("Overall Winner: You 🎉")
elif computer_score > user_score:
    print("Overall Winner: Computer 🤖")
else:
    print("Overall Result: It's a Tie!")

print("\nThank you for playing!")
print("=" * 45)