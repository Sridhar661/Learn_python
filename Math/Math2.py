# numbers = [10, 45, 23, 89, 67, 89, 34]
# numbers.sort()
# print(numbers[4])
    
numbers = [-50, -10, -25, -5]
largest = float("-inf")

for num in numbers:
    if num > largest:
        largest = num

print(largest)  # -5    
  
    