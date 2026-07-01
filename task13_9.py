import numpy as np

arr = np.random.randint(1, 51, 20)                     # Generate a 1D array of 20 random integers between 1 and 50.
matrix = arr.reshape(4, 5)                             # Reshape the array into a 4x5 matrix.

print("4x5 Matrix:")                                   # Print the matrix.
print(matrix)
print("\nSum:", matrix.sum())                          # Print the sum of all elements.
print("Mean:", matrix.mean())                          # Print the mean of all elements.
print("Standard Deviation:", matrix.std())             # Print the standard deviation.
print("Maximum Value in Each Row:", matrix.max(axis=1)) # Print the maximum value in each row.