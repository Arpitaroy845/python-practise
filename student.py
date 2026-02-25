#Write a program to implement struct in C. Create a structure of Student with RNo, Name and other credentials with proper datatype and print the same. 
class Student:
    def __init__(self, rno, name, age, grade):
        self.rno = rno
        self.name = name
        self.age = age
        self.grade = grade

student1 = Student(101, "Alice", 20, "A")
student2 = Student(102, "Bob", 22, "B")

print("Student 1:")
print("Roll No:", student1.rno)
print("Name:", student1.name)
print("Age:", student1.age)
print("Grade:", student1.grade)

print("\nStudent 2:")
print("Roll No:", student2.rno)
print("Name:", student2.name)
print("Age:", student2.age)
print("Grade:", student2.grade)