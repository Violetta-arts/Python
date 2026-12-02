class Rectangle:
    """Клас прямокутника зі сторонами a та b."""

    def __init__(self, a, b):
        """Створює прямокутник із перевіркою додатності сторін."""
        if a <= 0 or b <= 0:
            raise ValueError("Сторони мають бути додатними")
        self.a = a
        self.b = b

    def area(self):
        """Обчислює площу прямокутника."""
        return self.a * self.b

    def perimeter(self):
        """Обчислює периметр прямокутника."""
        return 2 * (self.a + self.b)

    def is_square(self):
        """Перевіряє, чи є прямокутник квадратом."""
        return self.a == self.b

    @property
    def diagonal(self):
        """Повертає довжину діагоналі."""
        return (self.a ** 2 + self.b ** 2) ** 0.5

    def __str__(self):
        """Рядкове подання для користувача."""
        return f"Прямокутник {self.a}x{self.b}"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Rectangle({self.a}, {self.b})"


if __name__ == "__main__":
    r = Rectangle(3, 4)
    print(r, "| площа:", r.area(), "| периметр:", r.perimeter(), "| діагональ:", r.diagonal)
    assert r.area() == 12
    assert r.perimeter() == 14
    assert r.diagonal == 5.0
    assert Rectangle(5, 5).is_square() == True
