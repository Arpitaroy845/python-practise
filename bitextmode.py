#WAP that opens a file for reading and displays the contents of the file in binary mode and text mode. 

filename = input("Enter the filename: ")

# Reading in text mode
try:
    with open(filename, 'r') as f:
        print("Contents in text mode:")
        print(f.read())
except FileNotFoundError:
    print("File not found.")

# Reading in binary mode
try:
    with open(filename, 'rb') as f:
        print("\nContents in binary mode:")
        print(f.read())
except FileNotFoundError:
    print("File not found.")