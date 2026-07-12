
secret_word = "giraffe"
guess = ""
play_again = "yes"
guess_limit: int = 5

while play_again == "yes":
    while guess_limit > 0:
        guess = input("Enter your guess: ")
        if guess != secret_word:
            print("You lose!")
            guess_limit -= 1
        else:
            print("You win!")
            break



        if guess_limit > 0:
            print('Guesses left: ', guess_limit)
        else:
            print("Game over! The word is: ", secret_word)

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again == 'no':
        print("Closing...")

