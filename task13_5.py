import numpy as np                                  # Importing Numpy as np.
arr = np.random.rand(10)
print("\n1D Array of 10 Random Numbers:",arr)       # Printing 10 random numbers between 0 and 1. 

arr1 = np.random.randn(3,3)
print("\n3*3 Matrix of Random Numbers:",arr1)       # 3*3 matrix of random numbers from standard normal distribution.

arr2 = np.random.randint(10,51,(4,5))
print("\n4*5 Random Integers(10 to 50)",arr2)       #4*5 array of random integers.
