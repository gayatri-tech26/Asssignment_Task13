import numpy as np
matrix = np.random.randint(1, 101, (4, 4))                  # Create a 4x4 matrix of random integers between 1 and 100.

print("Matrix:")                                
print(matrix)                                               # Print the matrix.

print("\nShape:", matrix.shape)                             # Print the shape of the matrix.
print("Dimension (ndim):", matrix.ndim)                     # Print the dimension of the matrix.
print("Total Number of Elements (size):", matrix.size)      # Print total number of elements.
print("Data Type:", matrix.dtype)                           # Print the data type.
print("Minimum Value:", matrix.min())                       # Print the minimum value.
print("Maximum Value:", matrix.max())                       # Print the maximum value.