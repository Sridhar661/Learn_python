# def linear_search(data, target):
#     print(f"Searching for {target} in the list...")
#     for i in range(len(data)):
#         print(f"checking item at index {i}: {data[i]}")
#         if data[i] == target:
#             print(" Target found!")
#             return i
#     print(" Target not found.")
#     return -1


# my_list = [5, 12, 8, 23, 16, 2, 38]
# target_value = 16
# result_index = linear_search(my_list, target_value)
# print(f"\n Final Result: Target {target_value} is at index {result_index}")



def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # index கிடைச்சா return பண்ணும்
    return -1

numbers = [45, 12, 78, 23, 56]
print(linear_search(numbers, 23))  # Output: 3