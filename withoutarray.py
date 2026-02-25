#WAP to find the maximum, minimum, sum and average of n numbers without using array. 
n = int(input("Enter the number of inputs: "))
max_val = float('-inf')
min_val = float('inf')
sum_val = 0
for i in range(n):
    num = int(input("Enter a number: "))
    sum_val += num
    if num > max_val:
        max_val = num
    if num < min_val:
        min_val = num
average = sum_val / n
print("Maximum:", max_val)
print("Minimum:", min_val)
print("Sum:", sum_val)
print("Average:", average)