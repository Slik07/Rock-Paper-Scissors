# Rock, Paper, Scissors

A command-line **Rock, Paper, Scissors** game written in Python. The computer randomly picks a move, validates the player's input, compares both choices, and prints the outcome.

## Features

* **Random Computer Move:** Uses Python's `random` module to pick randomly from `rock`, `paper`, or `scissors`.
* **Input Validation:** Normalizes casing and whitespace, and prints an error message if the player enters an invalid choice.
* **Win/Loss/Tie Logic:** Compares the player's move against the computer's move and displays the result.

## Requirements

* Python 3.8+ (uses only the built-in `random` module—no external dependencies required).

## How to Run

1. Clone or download the repository and open a terminal in the project folder:
   ```bash
   git clone https://github.com<YOUR-USERNAME>/<YOUR-REPO-NAME>.git
   cd <YOUR-REPO-NAME>
   ```

2. Run the game:
   ```bash
   python rock_paper_scissors.py
   ```

## Example Gameplay

```text
Enter rock, paper, or scissors: rock
Computer chose: scissors
You win!
```

Invalid input example:

```text
Enter rock, paper, or scissors: lizard
Error: Invalid input. Please choose 'rock', 'paper', or 'scissors'.
```

## Game Rules

* **Rock** beats **Scissors**
* **Scissors** beats **Paper**
* **Paper** beats **Rock**
* Matching choices result in a **tie**

## Project Structure

```text
.
├── rock_paper_scissors.py   # Main game script
└── README.md                # Project documentation
```
