import math


class Fraction:
    """Клас звичайного дробу num/den."""

    def __init__(self, num, den):
        """Створює скорочений дріб із перевіркою знаменника."""
        if den == 0:
            raise ValueError("Знаменник не може дорівнювати нулю")
        if den < 0:
            num = -num
            den = -den
        g = math.gcd(abs(num), den)
        self.num = num // g
        self.den = den // g

    def to_float(self):
        """Переводить дріб у десяткове число."""
        return self.num / self.den

    def __add__(self, other):
        """Додає два дроби."""
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)

    def __mul__(self, other):
        """Множить два дроби."""
        return Fraction(self.num * other.num, self.den * other.den)

    def __eq__(self, other):
        """Перевіряє рівність дробів."""
        return self.num == other.num and self.den == other.den

    def __lt__(self, other):
        """Порівнює, чи перший дріб менший за другий."""
        return self.num * other.den < other.num * self.den

    def __str__(self):
        """Зрозумілий вивід дробу."""
        return f"{self.num}/{self.den}"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Fraction({self.num}, {self.den})"


if __name__ == "__main__":
    f1 = Fraction(2, 4)
    f2 = Fraction(1, 3)
    print("f1 =", f1, "| f1 + f2 =", f1 + f2, "| f1 * f2 =", f1 * f2)
    assert f1 == Fraction(1, 2)
    assert f1 + f2 == Fraction(5, 6)
    assert f2 < f1
    assert f1.to_float() == 0.5