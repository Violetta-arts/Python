class Student:
    """Клас студента з оцінками."""

    def __init__(self, name, group):
        """Створює студента із прізвищем та групою."""
        if not name or not group:
            raise ValueError("Прізвище та група не можуть бути порожніми")
        self.name = name
        self.group = group
        self.grades = []

    def add_grade(self, score):
        """Додає оцінку з перевіркою діапазону 0..100."""
        if score < 0 or score > 100:
            raise ValueError("Оцінка має бути від 0 до 100")
        self.grades.append(score)

    def average(self):
        """Повертає середній бал студента."""
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def best(self):
        """Повертає найкращу оцінку."""
        if len(self.grades) == 0:
            return 0
        return max(self.grades)

    def ects(self):
        """Повертає оцінку за шкалою ECTS на основі середнього бала."""
        bal = self.average()
        if bal >= 90:
            return "A"
        elif bal >= 82:
            return "B"
        elif bal >= 74:
            return "C"
        elif bal >= 64:
            return "D"
        elif bal >= 60:
            return "E"
        elif bal >= 35:
            return "FX"
        return "F"

    def __len__(self):
        """Повертає кількість оцінок."""
        return len(self.grades)

    def __str__(self):
        """Зрозумілий вивід студента."""
        return f"Студент {self.name} ({self.group}), середній бал: {self.average():.1f} ({self.ects()})"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"Student({self.name!r}, {self.group!r})"


if __name__ == "__main__":
    s = Student("Коваль", "КН-21")
    s.add_grade(90)
    s.add_grade(94)
    print(s)
    assert len(s) == 2
    assert s.average() == 92.0
    assert s.ects() == "A"