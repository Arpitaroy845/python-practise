#WAP to take a number as input and print all the even numbers up to that number using while and for loop. 

#using while loop
num = int(input("Enter a number: "))
print("Even numbers using while loop:")
i = 2
while i <= num:
    print(i)
    i += 2

#using for loop
print("Even numbers using for loop: ")
for i in range(2, num + 1, 2):
    print(i)