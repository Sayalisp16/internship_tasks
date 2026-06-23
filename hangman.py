import random

def hangman():
    words = ["python", "computer", "science", "programming", "developer"]
    secret_word = random.choice(words)

    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6

    display_word = ["_"] * len(secret_word)

    print("=" * 40)
    print("WELCOME TO HANGMAN GAME")
    print("=" * 40)

    while incorrect_guesses < max_attempts and "_" in display_word:
        print("\nWord:", " ".join(display_word))
        print("Remaining Attempts:", max_attempts - incorrect_guesses)

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct Guess!")
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    display_word[i] = guess
        else:
            incorrect_guesses += 1
            print("Wrong Guess!")

    if "_" not in display_word:
        print("\nCongratulations! You Won!")
        print("The word was:", secret_word)
    else:
        print("\nGame Over!")
        print("The word was:", secret_word)

hangman()
