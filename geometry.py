import math

class Shape:
    """Базовый класс для фигур."""
    def area(self):
        raise NotImplementedError("Метод area() должен быть реализован в подклассе.")

class Circle(Shape):
    """Класс для круга."""
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Triangle(Shape):
    """Класс для треугольника."""
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        # Используем формулу Герона для вычисления площади треугольника
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def is_right_triangle(self):
        # Проверяем, является ли треугольник прямоугольным
        sides = sorted([self.a, self.b, self.c])
        return math.isclose(sides[0]**2 + sides[1]**2, sides[2]**2)

def calculate_area(shape):
    """Вычисляет площадь фигуры без знания её типа."""
    if not isinstance(shape, Shape):
        raise TypeError("Объект должен быть экземпляром класса Shape.")
    return shape.area()
