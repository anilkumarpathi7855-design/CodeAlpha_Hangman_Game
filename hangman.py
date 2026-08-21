import random


# Hangman stages
HANGMAN_PICS = [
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


def play_hangman():

    # Predefined words
    words = [
        "python",
        "computer",
        "programming",
        "developer",
        "internship"
    ]

    # Select random word
    word = random.choice(words)

    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("\n=================================")
    print("      WELCOME TO HANGMAN GAME")
    print("=================================")

    while wrong_guesses < max_wrong_guesses:

        # Display hangman
        print(HANGMAN_PICS[wrong_guesses])

        # Display guessed word
        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Guessed letters:", " ".join(guessed_letters))

        # Check if player won
        if "_" not in display_word:
            print("\n🎉 Congratulations!")
            print("You guessed the word correctly!")
            print("The word was:", word)
            break

        # User input
        guess = input("\nEnter a letter: ").lower()

        # Validate input
        if len(guess) != 1:
            print("⚠ Please enter only one letter!")
            continue

        if not guess.isalpha():
            print("⚠ Please enter a valid alphabet letter!")
            continue

        # Check repeated guess
        if guess in guessed_letters:
            print("⚠ You already guessed this letter!")
            continue

        # Store guessed letter
        guessed_letters.append(guess)

        # Check correct or wrong
        if guess in word:
            print("✅ Correct guess!")
        else:
            wrong_guesses += 1

            remaining = max_wrong_guesses - wrong_guesses

            print("❌ Wrong guess!")
            print("Remaining chances:", remaining)

    # Game over
    if wrong_guesses == max_wrong_guesses:
        print(HANGMAN_PICS[wrong_guesses])
        print("\n💀 GAME OVER!")
        print("You used all 6 incorrect guesses.")
        print("The correct word was:", word)


# Play again loop
while True:

    play_hangman()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("\nThanks for playing Hangman Game! 👋")
        break