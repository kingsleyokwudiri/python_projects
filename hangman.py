import random


def main():
    word_list = ["Nintendo Switch", "Playstation 5", "Xbox Series X", "Steam Deck"]
    secret_word = random.choice(word_list).lower()
    # Creates a version of the word that is hidden with underscores
    # len() tells you how many items are inside something
    # When you use * with a list, it repeats the list a certain number of times, in this case the number of letters
    # Spaces stay visible so multi-word titles are easier to read
    hidden_word = [" " if letter == " " else "_" for letter in secret_word]
    # Keeps track of letters the user has guessed
    # This is a list
    guessed_letters = []
    lives = 6  # Number of wrong guesses allowed

    while "_" in hidden_word and lives > 0:
        print("\nCurrent word:", " ".join(hidden_word))
        print("Guessed letters:", ", ".join(guessed_letters))
        print("Lives left:", lives)

        guess = input("Guess a letter or number: ").lower()

        # Input validation: only one letter or number at a time, not guessed before
        if len(guess) != 1 or not guess.isalnum():
            print("Please enter a single letter or number.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        # to add something to a list in python, you use: list_name.append(item)
        guessed_letters.append(guess)

        # Check if the guess is in the word
        if guess in secret_word:
            for i, letter in enumerate(secret_word):
                if letter == guess:
                    hidden_word[i] = guess
            print("Good guess!")
        else:
            lives -= 1
            print("Wrong guess!")

    if "_" in hidden_word:
        print("\nGame over! The word was:", secret_word)
    else:
        print("\nYou win! The word was:", secret_word)


if __name__ == "__main__":
    main()
