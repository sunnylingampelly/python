"""
Day 7 - Project 1: Number Guessing Game
=======================================
Reference solution. Try to build your own version FIRST!

Concepts used (all from Week 1):
- import random, random.randint()
- input(), str.strip(), str.isdigit(), int()
- while loops, break, continue
- if / elif / else
- f-strings

Run it:  python project1_guessing_game.py
"""

import random

LOWEST = 1
HIGHEST = 100
MAX_ATTEMPTS = 7

print("=== Number Guessing Game ===")

best_score = None   # fewest attempts in a winning game (None = no win yet)
games_played = 0

# Outer loop: one round = one full game. It repeats while the player wants to play.
while True:
    secret = random.randint(LOWEST, HIGHEST)   # created ONCE per game
    attempts = 0
    won = False
    games_played += 1

    print(f"\nI am thinking of a number between {LOWEST} and {HIGHEST}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")

    # Inner loop: one round = one guess
    while attempts < MAX_ATTEMPTS:
        text = input(f"Attempt {attempts + 1}/{MAX_ATTEMPTS} - your guess: ").strip()

        # 1. Validate: must be a whole number (invalid input is NOT counted)
        if not text.isdigit():
            print("Please type a whole number.")
            continue

        guess = int(text)

        # 2. Validate: must be inside the range
        if guess < LOWEST or guess > HIGHEST:
            print(f"Please stay between {LOWEST} and {HIGHEST}.")
            continue

        # 3. A valid guess -> count it
        attempts += 1

        # 4. Compare with the secret number
        if guess == secret:
            won = True
            break
        elif guess < secret:
            hint = "Too low!"
        else:
            hint = "Too high!"

        # Extra hint when the player is very close
        if abs(guess - secret) <= 5:
            hint += " (very close!)"
        print(hint)

    # After the inner loop: did we win or lose?
    if won:
        print(f"Correct! You found {secret} in {attempts} attempt(s).")
        if best_score is None or attempts < best_score:
            best_score = attempts
            print("New best score!")
    else:
        print(f"Out of attempts! The number was {secret}.")

    # Ask to play again. Only "y" or "yes" continue.
    again = input("Play again? (y/n): ").strip().lower()
    if again not in ("y", "yes"):
        break

# Final summary
print(f"\nGames played: {games_played}")
if best_score is not None:
    print(f"Best score: {best_score} attempt(s)")
print("Thanks for playing!")
