import random
import sys

# Core game rules layout: dict key beats dict value
RULES = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}


def get_computer_choice():
    """Generates a random choice for the computer based on available rules."""
    return random.choice(list(RULES.keys()))


def get_user_choice():
    while True:
        try:
            user_input = input("Enter Rock, Paper, or Scissors (or 'quit' to exit): ").strip().lower()

            # Allow clean exit
            if user_input == "quit":
                return "quit"

            # Check if input is a valid move
            if user_input in RULES:
                return user_input

            # If input is anything else, raise a custom feedback message
            print("❌ Invalid input! Please type 'rock', 'paper', or 'scissors'.\n")

        except (KeyboardInterrupt, EOFError):
            # Handles unexpected terminal closures or Ctrl+C gracefully
            print("\n\nGame interrupted. Goodbye!")
            sys.exit(0)


def determine_winner(user, computer):
    """Compares choices and returns the round result."""
    if user == computer:
        return "tie"
    if RULES[user] == computer:
        return "user"
    return "computer"


def start_game_loop():
    user_score = 0
    computer_score = 0

    print("=========================================")
    print(" 🎮 ROCK, PAPER, SCISSORS ULTIMATE 🎮  ")
    print("=========================================")
    print("Rules: Rock beats Scissors | Paper beats Rock | Scissors beats Paper")
    print("-----------------------------------------\n")

    while True:
        user_choice = get_user_choice()

        if user_choice == "quit":
            print("\n=========================================")
            print("🏁 GAME OVER — FINAL SCORES 🏁")
            print(f"👤 You: {user_score} wins")
            print(f"🤖 Computer: {computer_score} wins")
            print("=========================================")
            print("Thanks for playing! Goodbye.")
            break

        computer_choice = get_computer_choice()
        print(f"\n👉 You chose: {user_choice.upper()}")
        print(f"🤖 Computer chose: {computer_choice.upper()}")

        # Process results
        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print(f"🤝 It's a tie! Both chose {user_choice}.\n")
        elif result == "user":
            print(f"🎉 You won this round! {user_choice.upper()} beats {computer_choice.upper()}.\n")
            user_score += 1
        else:
            print(f"💀 Computer won this round! {computer_choice.upper()} beats {user_choice.upper()}.\n")
            computer_score += 1

        # Display persistent scoreboard status
        print(f"📊 Score Status -> You: [{user_score}] | Computer: [{computer_score}]")
        print("-" * 41)


if __name__ == "__main__":
    start_game_loop()
