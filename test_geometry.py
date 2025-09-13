import unittest
import math
from geometry import Circle, Triangle, calculate_area

class TestGeometry(unittest.TestCase):
    def test_circle_area(self):
        circle = Circle(radius=5)
        self.assertAlmostEqual(circle.area(), math.pi * 25, places=5)

    def test_triangle_area(self):
        triangle = Triangle(a=3, b=4, c=5)
        self.assertAlmostEqual(triangle.area(), 6.0, places=5)

    def test_right_triangle(self):
        triangle = Triangle(a=3, b=4, c=5)
        self.assertTrue(triangle.is_right_triangle())

        triangle = Triangle(a=3, b=4, c=6)
        self.assertFalse(triangle.is_right_triangle())

    def test_calculate_area(self):
        circle = Circle(radius=5)
        triangle = Triangle(a=3, b=4, c=5)

        self.assertAlmostEqual(calculate_area(circle), math.pi * 25, places=5)
        self.assertAlmostEqual(calculate_area(triangle), 6.0, places=5)

    def test_invalid_shape(self):
        with self.assertRaises(TypeError):
            calculate_area("not_a_shape")

if __name__ == "__main__":
    unittest.main()

