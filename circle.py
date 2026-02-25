#WAP which takes the radius of a circle as input from the user, passes it to another function that computes the area and the circumference of the circle and displays the value of area and circumference from the main() function. 

def compute_area_circumference(radius):
    pi = 3.1416
    area = pi * radius ** 2
    circumference = 2 * pi * radius
    return area, circumference

radius = float(input("Enter the radius: "))
area, circumference = compute_area_circumference(radius)

print("Area:", area)
print("Circumference:", circumference)