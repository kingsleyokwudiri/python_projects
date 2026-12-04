import numpy as np

array = np.array([[1, 2, 3, 4], 
                  [5, 6, 7, 8], 
                  [9, 10, 11, 12], 
                  [13, 14, 15, 16]])

# the ending index is exclusive
# array[start:end:step]
print(array[0:4:2]) 
# returns the first 3 columns among all rows
print(array[:, 0:3])
# returns the columns after the first one in steps of 2 across all rows
print(array[:, 1::2])
# returns the first 2 columns across the first 2 rows
print(array[0:2, 0:2])
