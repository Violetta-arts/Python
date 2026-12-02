class Time:
    """Клас часу (години, хвилини, секунди)."""

    def __init__(self, h, m=0, s=0):
        """Створює момент часу з перевіркою меж."""
        if h < 0 or m < 0 or m >= 60 or s < 0 or s >= 60:
            raise ValueError("Некоректні значення часу")
        self.h = h
        self.m = m
        self.s = s

    def to_seconds(self):
        """Переводить час у загальну кількість секунд."""
        return self.h * 3600 + self.m * 60 + self.s

    def __add__(self, other):
        """Додає два моменти часу з переносом."""
        total = self.to_seconds() + other.to_seconds()
        return Time(total // 3600, (total % 3600) // 60, total % 60)

    def __sub__(self, other):
        """Віднімає менший час від більшого."""
        diff = self.to_seconds() - other.to_seconds()
        if diff < 0:
            raise ValueError("Різниця часу не може бути від'ємною")
        return Time(diff // 3600, (diff % 3600) // 60, diff % 60)

    def __lt__(self, other):
        """Порівнює два моменти часу."""
        return self.to_seconds() < other.to_seconds()

    def __eq__(self, other):
        """Перевіряє рівність двох моментів часу."""
        return self.to_seconds() == other.to_seconds()

    def __str__(self):
        """Зрозумілий вивід часу."""
        return f"{self.h}:{self.m:02d}:{self.s:02d}"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Time({self.h}, {self.m}, {self.s})"


if __name__ == "__main__":
    t1 = Time(1, 40, 50)
    t2 = Time(0, 30, 20)
    print("t1 + t2 =", t1 + t2, "| t1 - t2 =", t1 - t2)
    assert t1 + t2 == Time(2, 11, 10)
    assert t1 - t2 == Time(1, 10, 30)
    assert t2 < t1
