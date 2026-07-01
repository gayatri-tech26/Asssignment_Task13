import numpy as np                      #importing numpy as np.
v1 = np.array([2, 4, 6, 8])             #creating two vectors.
v2 = np.array([1, 3, 5, 7])

add = v1 + v2                           #addtion of vector1 and vector2.
print("Addition=",add)

sub = v1 - v2                           #substraction of vector1 and vector2.
print("Substraction=",sub)

mul = v1 * v2                           #element wise multiplication of vector1 and vector2.
print("Multiplication=",mul)

dots = v1 @ v2                          #dot product of vector1 and vector2.
print("Dot Product=",dots)