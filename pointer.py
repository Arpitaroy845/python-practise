#WAP using pointers to copy a string to another string variable without using library function. 
string1 = input("Enter the first string: ")
string2 = ""
length = len(string1)
i = 0
while i < length:
    string2 += string1[i]
    i += 1
print("Copied string:", string2)