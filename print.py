#WAP to perform following actions on an array entered by the user: a) Print the even-valued elements b) Print the odd-valued elements c) Print the array in reverse order 
n = int(input("Enter the number of elements in the array: "))
arr = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)
print("The array is:", arr)
print("Even-valued elements:")
for i in range(n):
    if arr[i] % 2 == 0:
        print(arr[i])
print("Odd-valued elements:")
for i in range(n):
    if arr[i] % 2 != 0:
        print(arr[i])
print("Array in reverse order:")
for i in range(n-1, -1, -1):
    print(arr[i])