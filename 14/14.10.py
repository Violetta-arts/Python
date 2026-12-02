class Person:
    """Базовий клас людини."""

    def __init__(self, name, age):
        """Ініціалізує прізвище та вік."""
        if not name or age <= 0:
            raise ValueError("Некоректні дані людини")
        self.name = name
        self.age = age

    def info(self):
        """Повертає інформацію про людину."""
        return f"Особа: {self.name}, вік {self.age}"

    def __str__(self):
        """Зрозумілий вивід."""
        return self.info()

    def __repr__(self):
        """Подання для відлагодження."""
        return f"{type(self).__name__}({self.name!r}, {self.age})"


class Student(Person):
    """Клас студента (нащадок Person)."""

    def __init__(self, name, age, group, grades):
        """Ініціалізує студента з групою та оцінками."""
        super().__init__(name, age)
        self.group = group
        self.grades = list(grades)

    def info(self):
        """Перевизначений метод опису студента."""
        return f"Студент: {self.name}, {self.age} р., група {self.group}, оцінки: {self.grades}"


class Teacher(Person):
    """Клас викладача (нащадок Person)."""

    def __init__(self, name, age, subject, exp):
        """Ініціалізує викладача з предметом і стажем."""
        super().__init__(name, age)
        if exp < 0:
            raise ValueError("Стаж не може бути від'ємним")
        self.subject = subject
        self.exp = exp

    def info(self):
        """Перевизначений метод опису викладача."""
        return f"Викладач: {self.name}, {self.age} р., предмет: {self.subject}, стаж: {self.exp} р."


class University:
    """Клас університету зі списком людей."""

    def __init__(self, title):
        """Створює університет із назвою."""
        if not title:
            raise ValueError("Назва не може бути порожньою")
        self.title = title
        self.people = []

    def add(self, person):
        """Додає людину до університету."""
        if not isinstance(person, Person):
            raise ValueError("Можна додавати лише об'єкти Person")
        self.people.append(person)

    def students(self):
        """Повертає список лише студентів."""
        res = []
        for p in self.people:
            if isinstance(p, Student):
                res.append(p)
        return res

    def teachers(self):
        """Повертає список лише викладачів."""
        res = []
        for p in self.people:
            if isinstance(p, Teacher):
                res.append(p)
        return res

    def __len__(self):
        """Повертає загальну кількість людей в університеті."""
        return len(self.people)

    def __str__(self):
        """Зрозумілий вивід університету."""
        return f"Університет {self.title} (людей: {len(self)})"

    def __repr__(self):
        """Подання для відлагодження."""
        return f"University({self.title!r})"


if __name__ == "__main__":
    uni = University("НУ ЛП")
    uni.add(Student("Коваль", 19, "КН-21", [90, 85]))
    uni.add(Teacher("Шевченко", 45, "Алгоритмізація", 18))

    for person in uni.people:
        print(person.info())

    assert len(uni) == 2
    assert len(uni.students()) == 1
    assert len(uni.teachers()) == 1