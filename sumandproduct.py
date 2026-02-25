#WAP TO PRINT THE SUM AND PRODUCVT OF AN INTERGER
num = int(input("Enter an integer: "))
sum = 0
product = 1
for digit in str(num):
    sum += int(digit)
    product *= int(digit)
print("Sum:", sum)
print("Product:", product)
