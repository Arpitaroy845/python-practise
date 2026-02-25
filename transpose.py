#WAP Write a program to take a matrix from the user and print the transpose of the same
rows = int(input("Enter the number of rows: "))
cols = int(input("Enter the number of columns: "))
matrix = []
print("Enter the matrix elements row-wise:")
for i in range(rows):
    row = []
    for j in range(cols):
        element = int(input(f"Enter element [{i}][{j}]: "))
        row.append(element)
    matrix.append(row)
print("Original Matrix:")
for i in range(rows):
    for j in range(cols):
        print(matrix[i][j], end=" ")
    print()
print("Transpose of the Matrix:")
for j in range(cols):
    for i in range(rows):
        print(matrix[i][j], end=" ")
    print()