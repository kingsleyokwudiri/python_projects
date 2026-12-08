def main():
    try_again = 'yes'
    while try_again == 'yes':
        try:
            score = int(input('Enter your score: '))
        except ValueError:
            print('Please enter a number')
            continue

        if score > 100 or score < 0:
            print('Invalid score')
        elif score >= 70 and score <= 100:
            print('Grade is A')
        elif score >= 60 and score <= 69:
            print('Grade is B')
        elif score >= 50 and score <= 59:
            print('Grade is C')
        elif score >= 45 and score <= 49:
            print('Grade is D')
        elif score >= 40 and score <= 44:
            print('Grade is E, just drop out already')
        else:
            print("You're a failure")
        try_again = input("Do you want to try again? (yes/no): ").lower()


if __name__ == "__main__":
    main()
