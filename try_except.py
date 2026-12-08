def main():
    try:
        answer = 10 / 0
        number = int(input("Enter a number: "))
        print(number)

    # prints out division by zero
    except ZeroDivisionError as err:
        print(err)
    except ValueError:
        print("Invalid input")


if __name__ == "__main__":
    main()
