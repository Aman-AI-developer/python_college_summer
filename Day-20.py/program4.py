#Question- Write a program to Find column-wise sum.
def column_wise_sum(matrix):
    if not matrix:
        return []

    sums = [0] * len(matrix[0])
    for row in matrix:
        for i in range(len(row)):
            sums[i] += row[i]
    return sums

# Example usage
if __name__ == "__main__":
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print("Matrix:")
    for row in matrix:
        print(row)
    print("Column-wise sums:", column_wise_sum(matrix))