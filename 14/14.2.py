import math


class Circle:
    """Клас кола з радіусом r."""

    def __init__(self, r):
        """Створює коло з перевіркою додатності радіуса."""
        if r <= 0:
            raise ValueError("Радіус має бути додатним")
        self.r = r

    def area(self):
        """Обчислює площу круга."""
        return math.pi * (self.r ** 2)

    def circumference(self):
        """Обчислює довжину кола."""
        return 2 * math.pi * self.r

    def scale(self, k):
        """Змінює радіус у k разів."""
        if k <= 0:
            raise ValueError("Коефіцієнт має бути додатним")
        self.r = self.r * k

    def __eq__(self, other):
        """Перевіряє рівність двох кіл за радіусом."""
        return self.r == other.r

    def __lt__(self, other):
        """Порівнює кола за радіусом для сортування."""
        return self.r < other.r

    def __str__(self):
        """Зрозумілий вивід кола."""
        return f"Коло(r={self.r})"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Circle({self.r})"


if __name__ == "__main__":
    c1 = Circle(5)
    c2 = Circle(2)
    c3 = Circle(5)
    circles = sorted([c1, c2])
    print("Відсортовані кола:", circles)
    assert c1 == c3
    assert c2 < c1
    c2.scale(3)
    assert c2.r == 6