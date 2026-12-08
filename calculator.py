# Simple Calculator
def main():
    print("Welcome to the Python Calculator!")
    try_again = "yes"

    while try_again == "yes":
        # Ask the user for two numbers
        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Please enter a number.")
            continue

        # Show available operations
        print("Choose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")

        # Get user's choice
        choice = input("Enter your choice (1/2/3/4): ")

        # Perform calculation
        if choice == '1':
            print(f"The result is: {num1 + num2}")
        elif choice == '2':
            print(f"The result is: {num1 - num2}")
        elif choice == '3':
            print(f"The result is: {num1 * num2}")
        elif choice == '4':
            if num2 != 0:
                print(f"The result is: {num1 / num2}")
            else:
                print("Error: Cannot divide by zero!")
        else:
            print("Invalid choice, Please select 1, 2, 3, or 4.")
            continue

        try_again = input("Do you want to try again? (yes/no): ").lower()


if __name__ == "__main__":
    main()
