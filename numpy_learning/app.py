import numpy as np
rng = np.random.default_rng()

fruits = np.array(["apple", "orange", "coconut", "pineapple"])
fruit = rng.choice(fruits, 3)

print(fruit)







