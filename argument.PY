#Write a function to accept two arrays as argument and returns their sum as an array.

def sum_arrays(arr1, arr2):
    if len(arr1) != len(arr2):
        return "Arrays must be of same length"
    
    result = []
    for i in range(len(arr1)):
        result.append(arr1[i] + arr2[i])
    
    return result

n = int(input("Enter number of elements: "))

print("Enter elements of first array:")
arr1 = [int(input()) for _ in range(n)]

print("Enter elements of second array:")
arr2 = [int(input()) for _ in range(n)]

sum_array = sum_arrays(arr1, arr2)

print("Sum of arrays:", sum_array)