def main():
    # Stores the user's input in a variable
    num1 = input("Enter a number: ")
    num2 = input("Enter another number: ")
    result = num1 + num2
    print(result)
    # Code doesn't return expected value

    # The int function converts strings into integers
    num1 = input("Enter a number: ")
    num2 = input("Enter another number: ")
    result = int(num1) + int(num2)
    print(result)
    # Code works fine now but only with integers. Doesn't work with floats or other data types

    # The float function converts strings into floats
    num1 = input("Enter a number: ")
    num2 = input("Enter another number: ")
    result = float(num1) + float(num2)
    print(result)
    # Code works fine now, even with other data types


if __name__ == "__main__":
    main()
