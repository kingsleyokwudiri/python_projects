import numpy as np
# seed for getting consistent results
rng = np.random.default_rng(seed = 1)
# the 2nd number is exclusive
# the 3rd value is used for dimensional arrays
print(rng.integers(1, 6, (3, 2)))













