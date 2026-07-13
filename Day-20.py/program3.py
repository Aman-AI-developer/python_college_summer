#Question- Write a program to Find row-wise sum
def row_wise_sum(matrix):
    sums = []
    for row in matrix:
        sums.append(sum(row))
    return sums

# Example usage
if __name__ == "__main__":
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print("Matrix:")
    for row in matrix:
        print(row)
    print("Row-wise sums:", row_wise_sum(matrix))