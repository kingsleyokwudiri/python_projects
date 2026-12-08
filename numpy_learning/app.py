import numpy as np


def main():
    rng = np.random.default_rng()

    fruits = np.array(["apple", "orange", "coconut", "pineapple"])
    fruit = rng.choice(fruits, 3)

    print(fruit)


if __name__ == "__main__":
    main()
