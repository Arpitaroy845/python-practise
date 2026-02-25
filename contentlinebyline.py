#WAP that opens a file for reading and displays the contents of the file line by line on the screen. 

filename = input("Enter the filename: ")

try:
    with open(filename, 'r') as f:
        print("Contents of the file line by line:")
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("File not found.")