#WAP to implement union. Create a structure of Person with Pid, Name and other credentials with proper datatype and print the same. 
class Person:
    def __init__(self, pid, name, age, email):
        self.pid = pid
        self.name = name
        self.age = age
        self.email = email

person1 = Person(1, "Alice", 25, "alice@example.com")
person2 = Person(2, "Bob", 30, "bob@example.com")

print("Person 1:")
print("PID:", person1.pid)
print("Name:", person1.name)
print("Age:", person1.age)
print("Email:", person1.email)

print("\nPerson 2:")
print("PID:", person2.pid)
print("Name:", person2.name)
print("Age:", person2.age)
print("Email:", person2.email)