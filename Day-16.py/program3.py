#Question- Write a program to Find pair with given sum
def find_pair_with_sum(arr, target_sum):
    num_dict = {}
    for i, num in enumerate(arr):
        complement = target_sum - num
        if complement in num_dict:
            return (num_dict[complement], i)
        num_dict[num] = i
    return None