#Question- Write a program to Transpose matrix
def transpose_matrix(matrix):
    return [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]

# Example usage
if __name__ == "__main__":
    matrix = [[1, 2, 3], [4, 5, 6]]
    print("Original matrix:")
    for row in matrix:
        print(row)
    transposed = transpose_matrix(matrix)
    print("Transposed matrix:")
    for row in transposed:
        print(row)