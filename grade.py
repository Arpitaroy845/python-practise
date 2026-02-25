#WAP that calculates the grade of student based on their marks in a subject using nested if-else statements. Also print the range of marks for each grade using switch CASE.
marks = float(input("Enter the marks of the student: "))
match marks:
    case x if 90 <= x <= 100:
        print("Grade: A+")
        print("Range: 90-100")
    case x if 80 <= x < 90:
        print("Grade: A")
        print("Range: 80-89")
    case x if 70 <= x < 80:
        print("Grade: B")
        print("Range: 70-79")
    case x if 60 <= x < 70:
        print("Grade: C")
        print("Range: 60-69")
    case x if 50 <= x < 60:
        print("Grade: D")
        print("Range: 50-59")
    case _:
        print("Grade: F")