import numpy as np

A = np.array([[1, 2, 3],                                # Create Matrix A.
              [4, 5, 6],
              [7, 8, 9]])

B = np.array([[9, 8, 7],                                # Create Matrix B.
              [6, 5, 4],
              [3, 2, 1]])

addition = A + B                                        #matix addtion.
print("Matrix Addition:")
print(addition)

multiplication = A @ B                                  #matrix multiplication.
print("Matrix Multiplication:")
print(multiplication)

elementwise = A * B                                     # Element-wise Multiplication.
print("Element-wise Multiplication (A * B):")
print(elementwise)