from abc import ABC, abstractmethod
import math


class Shape(ABC):
    """Абстрактний базовий клас геометричної фігури."""

    @abstractmethod
    def area(self):
        """Обчислює площу фігури."""

    @abstractmethod
    def perimeter(self):
        """Обчислює периметр фігури."""

    def __str__(self):
        """Зрозумілий вивід фігури."""
        return f"{type(self).__name__} (площа={self.area():.2f}, периметр={self.perimeter():.2f})"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"{type(self).__name__}(area={self.area():.2f})"


class Rectangle(Shape):
    """Прямокутник зі сторонами a та b."""

    def __init__(self, a, b):
        """Перевіряє додатність сторін прямокутника."""
        if a <= 0 or b <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.a = a
        self.b = b

    def area(self):
        """Площа прямокутника."""
        return self.a * self.b

    def perimeter(self):
        """Периметр прямокутника."""
        return 2 * (self.a + self.b)


class Circle(Shape):
    """Коло з радіусом r."""

    def __init__(self, r):
        """Перевіряє додатність радіуса."""
        if r <= 0:
            raise ValueError("Радіус має бути додатним")
        self.r = r

    def area(self):
        """Площа круга."""
        return math.pi * (self.r ** 2)

    def perimeter(self):
        """Довжина кола."""
        return 2 * math.pi * self.r


class Triangle(Shape):
    """Трикутник зі сторонами a, b, c."""

    def __init__(self, a, b, c):
        """Перевіряє існування трикутника."""
        if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Некоректні сторони трикутника")
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        """Площа трикутника за формулою Герона."""
        p = self.perimeter() / 2
        return (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5

    def perimeter(self):
        """Периметр трикутника."""
        return self.a + self.b + self.c


if __name__ == "__main__":
    shapes = [Rectangle(4, 5), Circle(2), Triangle(3, 4, 5)]
    for i in range(len(shapes) - 1):
        for j in range(len(shapes) - 1 - i):
            if shapes[j].area() > shapes[j + 1].area():
                shapes[j], shapes[j + 1] = shapes[j + 1], shapes[j]

    for f in shapes:
        print(f)

    assert shapes[0].area() == 6.0
    assert round(shapes[1].area(), 2) == 12.57
    assert shapes[2].area() == 20.0