#Question- Write a program to Check symmetric matrix.
def is_symmetric(matrix):
    if not matrix or len(matrix) != len(matrix[0]):
        raise ValueError("Matrix must be square")

    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

# Example usage
if __name__ == "__main__":
    matrix = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
    print("Matrix:")
    for row in matrix:
        print(row)
    print("Is the matrix symmetric?", is_symmetric(matrix))