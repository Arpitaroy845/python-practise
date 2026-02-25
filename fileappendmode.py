#WAP that opens a file in append mode and allows the user to add text to the end of the file.
filename = input("Enter the filename: ")
text = input("Enter text to append: ")

try:
    with open(filename, 'a') as f:
        f.write(text + "\n")
    print("Text appended successfully.")
except FileNotFoundError:
    print("File not found.")