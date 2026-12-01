import numpy as np

array = np.array([[["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"]],
                  [["J", "K", "L"], ["M", "N", "O"], ["P", "Q", "R"]],
                  [["S", "T", "U"], ["V", "W", "X"], ["Y", "Z", "_"]]])

#  shows the depth, the no of rows and columns
print(array.shape)
# multidimensional indexing
print(array[0, 1, 1])

word = array[0, 0, 1] + array[0, 0, 0] + array[0, 1, 0]
print(word)