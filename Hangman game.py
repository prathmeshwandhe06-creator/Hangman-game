import random
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

words = ["engine", "chocolate", "lake", "dance", "earth"]

hangman_stages = [
    """
 +---+
 |   |
     |
     |
     |
     |
=========
""",
    """
 +---+
 |   |
 O   |
     |
     |
     |
=========
""",
    """
 +---+
 |   |
 O   |
 |   |
     |
     |
=========
""",
    """
 +---+
 |   |
 O   |
/|   |
     |
     |
=========
""",
    """
 +---+
 |   |
 O   |
/|\\  |
     |
     |
=========
""",
    """
 +---+
 |   |
 O   |
/|\\  |
/    |
     |
=========
""",
    """
 +---+
 |   |
 O   |
/|\\  |
/ \\  |
     |
=========
"""
]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

while True:
    clear_screen()

    print("===== HANGMAN GAME =====")
    print(hangman_stages[incorrect_guesses])

    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed Letters:", " ".join(guessed_letters))
    print("Remaining Attempts:", max_incorrect_guesses - incorrect_guesses)

    if all(letter in guessed_letters for letter in word):
        print("\n🎉 Congratulations! You guessed the word!")
        print("The word was:", word)
        break


    if incorrect_guesses == max_incorrect_guesses:
        print("\n💀 GAME OVER!")
        print("The correct word was:", word)
        break

    guess = input("\nEnter a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("\n❌ Please enter a single alphabet letter.")
        input("Press Enter to continue...")
        continue

    if guess in guessed_letters:
        print("\n⚠️ You already guessed that letter.")
        input("Press Enter to continue...")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("\n✅ Correct guess!")
    else:
        incorrect_guesses += 1
        print("\n❌ Wrong guess!")

    input("Press Enter to continue...")