#WAP that calculates the sum of the first n terms of the Fibonacci sequence, where n is entered by the user, using a for-loop. 
n = int(input("Enter the number of terms: "))
a, b = 0, 1
sum_fib = 0
for i in range(n):
    sum_fib += a
    a, b = b, a + b
print("Sum of first", n, "terms of Fibonacci sequence:", sum_fib)