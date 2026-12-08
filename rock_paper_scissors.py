import random


def play_game():
    choices = ['rock', 'paper', 'scissors']
    play_again = "yes"
    while play_again == "yes":
        remaining_attempts = 5
        computer_choice = random.choice(choices)
        print('Welcome to Rock, Paper, Scissors!')
        while remaining_attempts > 0:
            user_choice = input('Enter your choice (rock, paper, scissors): ').lower()

            if user_choice not in choices:
                print("Please pick from the choices.")
                continue

            remaining_attempts -= 1

            if user_choice == computer_choice:
                print(f"It's a tie! Remaining attempts: {remaining_attempts}")
            elif (user_choice == "rock" and computer_choice == "scissors") or \
                    (user_choice == "paper" and computer_choice == "rock") or \
                    (user_choice == "scissors" and computer_choice == "paper"):
                print(f"You win! Remaining attempts: {remaining_attempts}")
            else:
                print(f"Computer wins! Remaining attempts: {remaining_attempts}")

            if remaining_attempts == 0:
                print("😢 Game over!")

        play_again = input("Do you want to play again? (yes/no): ").lower()

    print('Closing game...')


if __name__ == "__main__":
    play_game()
