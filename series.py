#WAP to compute the sum of the first n terms of the following series S =1-2+3-4+5……
n = int(input("Enter the number of terms: "))
sum_series = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        sum_series -= i
    else:
        sum_series += i
print("Sum of the series is:", sum_series)