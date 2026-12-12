import random


def play_rock_paper_scissors() -> None:
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)

    player_choice = input("Enter rock, paper, or scissors: ").strip().lower()

    if player_choice not in options:
        print("Error: Invalid input. Please choose 'rock', 'paper', or 'scissors'.")
        return

    print(f"Computer chose: {computer_choice}")

    if player_choice == computer_choice:
        print("It's a tie!")
    elif (
        (player_choice == "rock" and computer_choice == "scissors")
        or (player_choice == "paper" and computer_choice == "rock")
        or (player_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win!")
    else:
        print("You lose!")


if __name__ == "__main__":
    play_rock_paper_scissors()
