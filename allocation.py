#WAP  to find sum of n elements entered by the user. To write this program, allocate memory dynamically using malloc() / calloc() functions or new operator. 

n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)   # dynamically adds memory

total = 0
for i in arr:
    total += i

print("Sum of elements =", total)