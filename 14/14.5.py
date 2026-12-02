class Vector:
    """Клас двовимірного вектора."""

    def __init__(self, x, y):
        """Створює вектор із координатами (x, y)."""
        if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
            raise ValueError("Координати мають бути числами")
        self.x = x
        self.y = y

    def __add__(self, other):
        """Додавання двох векторів."""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Віднімання двох векторів."""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        """Множення на число або скалярний добуток двох векторів."""
        if isinstance(other, Vector):
            return self.x * other.x + self.y * other.y
        return Vector(self.x * other, self.y * other)

    def __abs__(self):
        """Обчислює довжину вектора."""
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other):
        """Перевіряє рівність двох векторів."""
        return self.x == other.x and self.y == other.y

    def __neg__(self):
        """Повертає протилежний вектор."""
        return Vector(-self.x, -self.y)

    def __str__(self):
        """Зрозумілий вивід вектора."""
        return f"({self.x}; {self.y})"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Vector({self.x}, {self.y})"


if __name__ == "__main__":
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)
    print("v1 + v2 =", v1 + v2, "| скалярний добуток =", v1 * v2, "| довжина v1 =", abs(v1))
    assert v1 + v2 == Vector(4, 6)
    assert v1 * v2 == 11
    assert abs(v1) == 5.0
    assert -v2 == Vector(-1, -2)