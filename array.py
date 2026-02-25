#WAP to create an array with inputs from the user and print the same. 
n = int(input("Enter the number of elements in the array: "))
arr = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)
print("The array is:", arr)