def main():
    total = 0
    for counter in range(10):
        score = int(input('Enter score= '))
        total = total + score

    average = total / 10
    print(f'The average score for the students is= {average}')


if __name__ == "__main__":
    main()
