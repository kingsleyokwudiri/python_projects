import random

choices = ['rock', 'paper', 'scissors']
play_again = "yes"
while play_again == "yes":
    print('Welcome to Rock, Paper, Scissors!')
    try:
        user_choice = input('Enter your choice (rock, paper, scissors): ').lower()
    except ValueError:
        print("Please pick from the choices.")
        continue

    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
            (user_choice == "paper" and computer_choice == "rock") or \
            (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!!")
    else:
        print("Computer wins!!!")

    play_again = input("Do you want to play again? (yes/no):").lower()
    if (play_again == 'no'):
        print('Closing game...')
