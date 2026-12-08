def main():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print("Temperature in Fahrenheit:", fahrenheit)
    if celsius > 30:
        print("That's pretty hot!")  # if it is above 30 degrees Celsius
    else:
        print("That's pretty cold!")  # if it is below 30 degrees Celsius


if __name__ == "__main__":
    main()
