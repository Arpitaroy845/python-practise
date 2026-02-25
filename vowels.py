#WAP to take a string of length more than 10 and find the number of vowels in the string. Also print the position of the vowels in the string. 
string = input("Enter a string of length more than 10: ")
if len(string) <= 10:
    print("String length is not more than 10.")
else:
    vowels = "aeiouAEIOU"
    vowel_count = 0
    positions = []
    for i, char in enumerate(string):
        if char in vowels:
            vowel_count += 1
            positions.append(i)
    print("Number of vowels:", vowel_count)
    print("Positions of vowels:", positions)