# This loads Python's random module so that the game can generate a random secret number
import random


def main():
    # This sets a variable that controls whether the player wants to play another round of the game.
    play_again = "yes"
    # This is the replay loop, everything inside this loop is one full round of the game.
    while play_again == "yes":
        # This generates a new random number between 1 and 100 for the player to guess.
        secret_number = random.randint(1, 100)
        print("Welcome to the Number Guessing Game!")
        print("I'm thinking of a number between 1 and 100. Can you guess it?")
        # This sets a starting value for the player's guess
        guess = None
        # This gives the player 5 chances to guess the correct number each round
        remaining_attempts = 5
        # This is the main game loop, the player keeps guessing until they either win or lose
        while remaining_attempts > 0:
            # This makes sure the players enters a number
            try:
                guess = int(input("Enter your guess: "))
            except ValueError:
                print("Invalid input! Please enter an integer.")
                continue

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print("🎉 Correct! You guessed the number!")
                break
            # This subtracts 1 attempt after each guess
            remaining_attempts -= 1

            if remaining_attempts > 0:
                print("Guesses left:", remaining_attempts)
            else:
                print("😢 Game over! The number was:", secret_number)

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again == 'no':
            print("Closing...")


if __name__ == "__main__":
    main()
