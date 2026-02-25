#WAP that calculates the sum of the first n terms of an arithmetic series, where n, the first term and common difference of the series are entered by the user. 

n = int(input("Enter the number of terms: "))
a = int(input("Enter the first term: "))
d = int(input("Enter the common difference: "))
sum_arithmetic = n * (2 * a + (n - 1) * d) // 2
print("Sum of first", n, "terms of arithmetic series:", sum_arithmetic)