import random

# List of 5 predefined words
words = ["python", "safety", "computer", "gammer", "hangman"]

# Select a random word
secret_word = random.choice(words)

# Initialize game variables
guessed_letters = []
incorrect_guesses = 0
max_incorrect_guesses = 6

print("------ WELCOME TO HANGMAN-------")

print("Guess the word one letter at a time.")
print("You have only 6 incorrect guesses.\n")

while incorrect_guesses < max_incorrect_guesses:

    # Display hidden letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses left:",
          max_incorrect_guesses - incorrect_guesses)

    #  Check winning condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        print("The correct word was:", secret_word)
        break

    # Take input from player
    guess = input("\nGuess a letter: ").lower().strip()

    #  Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    # Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter. Try another.")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check correct or incorrect guess
    if guess in secret_word:
        print("Correct guess!")

    else:
        incorrect_guesses += 1
        print("Wrong guess!")

# Losing condition
else:
    print(" -------------GAME OVER!------------")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")