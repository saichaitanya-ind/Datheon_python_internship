import random
import os

with open(r"D:\deathon intern\task 1\words.txt", "r") as file:
    words = [word.strip().lower() for word in file if word.strip()]

secret_word = random.choice(words)
guessed_letters = set()
wrong_guesses = 0
max_attempts = 6

stages = [
    [" +---+", " |   |", "     |", "     |", "     |", "     |", "======="],
    [" +---+", " |   |", " O   |", "     |", "     |", "     |", "======="],
    [" +---+", " |   |", " O   |", " |   |", "     |", "     |", "======="],
    [" +---+", " |   |", " O   |", "/|   |", "     |", "     |", "======="],
    [" +---+", " |   |", " O   |", "/|\  |", "     |", "     |", "======="],
    [" +---+", " |   |", " O   |", "/|\  |", "/    |", "     |", "======="],
    [" +---+", " |   |", " O   |", "/|\  |", "/ \  |", "     |", "======="]
]

while wrong_guesses < max_attempts:
    os.system("cls" if os.name == "nt" else "clear")

    print("\n" + "\n".join(stages[wrong_guesses]))

    display_word = " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )

    print("\nWord:", display_word)
    print("Guessed letters:", ", ".join(sorted(guessed_letters)))
    print(f"Attempts remaining: {max_attempts - wrong_guesses}")

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter one letter only.")
        input("Press Enter to continue...")
        continue

    if guess in guessed_letters:
        print("Already guessed! Try another letter.")
        input("Press Enter to continue...")
        continue

    guessed_letters.add(guess)

    if guess not in secret_word:
        wrong_guesses += 1
        print("Wrong guess!")

    if all(letter in guessed_letters for letter in secret_word):
        os.system("cls" if os.name == "nt" else "clear")
        print("\n" + "\n".join(stages[wrong_guesses]))
        print(f"\nYou won! The word was {secret_word}.")
        break

else:
    os.system("cls" if os.name == "nt" else "clear")
    print("\n" + "\n".join(stages[wrong_guesses]))
    print(f"\nYou lost! The word was {secret_word}.")