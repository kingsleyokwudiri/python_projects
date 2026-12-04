import numpy as np

# broadcasting allows numpy to perform operations on arrays
# with different shapes by virtually expanding dimensions
# so they match the larger array's shape

array1 = np.array([[1, 2, 3, 4]])
array2 = np.array([[1], [2], [3], [4]])

# when matching dimensions, either need to be the same number
# or one of them has a value of 1
# read from right to left

print(array1.shape)
print(array2.shape)

print(array1 * array2)


