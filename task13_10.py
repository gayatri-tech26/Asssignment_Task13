import numpy as np

try:
    count = int(input("How many numbers do you want to generate? "))   # Take number of elements from user.

    if count <= 0:                                                     # Check for valid input.
        raise ValueError("Number must be greater than 0")

    arr = np.random.randint(10, 101, count)                            # Generate random numbers between 10 and 100.

    print("Array:",arr)                                                  # Print the array.

    print("Mean:", np.mean(arr))                                     # Print mean.
    print("Median:", np.median(arr))                                   # Print median.
    print("Standard Deviation:", np.std(arr))                          # Print standard deviation.

    print("Minimum Value:", np.min(arr))                               # Print minimum value.
    print("Maximum Value:", np.max(arr))                               # Print maximum value.

    root = int(np.sqrt(count))                                         # Find square root of count.

    if root * root == count:                                           # Check if reshaping into square matrix is possible.
        matrix = arr.reshape(root, root)                               # Reshape into 2D array.

        print("2D Matrix:")                                          # Print 2D matrix.
        print(matrix)

        print("Row-wise Sum:", matrix.sum(axis=1))                   # Print row-wise sum.
    else:
        print("Cannot reshape into a square 2D array.")              # Display message if reshape is not possible.

except ValueError as e:
    print("Invalid Input:", e)                                         # Handle invalid input.

except Exception as e:
    print("Error:", e)                                                 # Handle other errors.