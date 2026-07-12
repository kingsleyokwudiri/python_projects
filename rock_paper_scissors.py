import random

choices = ['rock', 'paper', 'scissors']
play_again = "yes"
while play_again == "yes":
    remaining_attempts = 5
    computer_choice = random.choice(choices)
    print('Welcome to Rock, Paper, Scissors!')
    while remaining_attempts > 0:
        try:
            user_choice = input('Enter your choice (rock, paper, scissors): ').lower()
        except ValueError:
            print("Please pick from the choices.")
            continue


        remaining_attempts -= 1
        if remaining_attempts > 0:
            print("Guesses left:", remaining_attempts)
        else:
            print("😢 Game over!")



        if user_choice == computer_choice:
            print("It's a tie! Remaining attempts: " + remaining_attempts)
        elif (user_choice == "rock" and computer_choice == "scissors") or \
                (user_choice == "paper" and computer_choice == "rock") or \
                (user_choice == "scissors" and computer_choice == "paper"):
            print("You win! Remaining attempts: " + remaining_attempts)
        else:
            print("Computer wins!!! Remaining attempts: " + remaining_attempts)

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if (play_again == 'no'):
            print('Closing game...')
            
