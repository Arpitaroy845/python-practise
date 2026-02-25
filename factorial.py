#WAP  to calculate Factorial of a number (i) using recursion, (ii) using iteration 
def factorial_recursive(n):
    if n == 0:
        return 1
    else:
        return n * factorial_recursive(n-1)

def factorial_iterative(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result


n = int(input("Enter a number: "))

print("Factorial using recursion:", factorial_recursive(n))
print("Factorial using iteration:", factorial_iterative(n))