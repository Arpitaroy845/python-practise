#WAP that takes two integers as input and finds their greatest common divisor (GCD) using nested while loops and if statements. 
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if num1 > num2:
    smaller = num2
else:
    smaller = num1
i = 1
while i <= smaller:
    if num1 % i == 0 and num2 % i == 0:
        gcd = i
    i += 1
print("GCD of", num1, "and", num2, "is:", gcd)