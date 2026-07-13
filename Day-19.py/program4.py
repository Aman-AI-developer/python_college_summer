#Question- Write a program to Find diagonal sum
def diagonal_sum(matrix):
    if not matrix or len(matrix) != len(matrix[0]):
        raise ValueError("Matrix must be square")

    sum = 0
    for i in range(len(matrix)):
        sum += matrix[i][i]
    return sum

# Example usage
if __name__ == "__main__":
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print("Matrix:")
    for row in matrix:
        print(row)
    print("Sum of diagonal elements:", diagonal_sum(matrix))