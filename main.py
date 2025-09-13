from geometry import Circle, Triangle, calculate_area

circle = Circle(radius=5)
triangle = Triangle(a=3, b=4, c=5)

print("Площадь круга:", calculate_area(circle))
print("Площадь треугольника:", calculate_area(triangle))
print("Треугольник прямоугольный?", triangle.is_right_triangle())
