#Question- Write a program to Subtract matrices
def subtract_matrices(matrix1, matrix2):
    if len(matrix1) != len(matrix2) or len(matrix1[0]) != len(matrix2[0]):
        raise ValueError("Matrices must have the same dimensions")

    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] - matrix2[i][j])
        result.append(row)

    return result

# Example usage
if __name__ == "__main__":
    matrix1 = [[1, 2, 3], [4, 5, 6]]
    matrix2 = [[7, 8, 9], [10, 11, 12]]
    print("Matrix 1:")
    for row in matrix1:
        print(row)
    print("Matrix 2:")
    for row in matrix2:
        print(row)
    result = subtract_matrices(matrix1, matrix2)
    print("Difference of matrices:")
    for row in result:
        print(row)