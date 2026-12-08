def main():
    secret_word = "giraffe"
    play_again = "yes"

    while play_again == "yes":
        guess = ""
        guess_limit = 5

        while guess_limit > 0 and guess != secret_word:
            guess = input("Enter your guess: ")
            if guess == secret_word:
                print("You win!")
            else:
                guess_limit -= 1
                if guess_limit > 0:
                    print("Wrong guess! Guesses left:", guess_limit)
                else:
                    print("Game over! The word is:", secret_word)

        play_again = input("Do you want to play again? (yes/no): ").lower()

    print("Closing...")


if __name__ == "__main__":
    main()
