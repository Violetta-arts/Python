class InvalidGradeError(ValueError):
    """Бал поза межами 0..100."""


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        return None


def check_grade(score):
    if score < 0 or score > 100:
        raise InvalidGradeError(f"Бал {score} має бути від 0 до 100")
    return score


print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))
print("10 / 'a' =", safe_divide(10, "a"))

try:
    print("Перевірка 85:", check_grade(85))
    print("Перевірка 120:", check_grade(120))
except InvalidGradeError as e:
    print("Спіймано власне виключення:", e)