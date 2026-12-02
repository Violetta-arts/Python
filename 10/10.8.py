def is_palindrome_iter(s):
    """Перевіряє, чи є рядок паліндромом циклом."""
    bukvy = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюяabcdefghijklmnopqrstuvwxyz"
    t = ""
    for c in s.lower():
        if c in bukvy:
            t = t + c
    return t == t[::-1]


def is_palindrome_rec(s):
    """Перевіряє, чи є рядок паліндромом рекурсивно."""
    bukvy = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюяabcdefghijklmnopqrstuvwxyz"
    t = ""
    for c in s.lower():
        if c in bukvy:
            t = t + c
    if len(t) <= 1:
        return True
    if t[0] != t[-1]:
        return False
    return is_palindrome_rec(t[1:-1])


assert is_palindrome_iter("ротатор") == True
assert is_palindrome_iter("програма") == False
assert is_palindrome_iter("") == True

assert is_palindrome_rec("ротатор") == True
assert is_palindrome_rec("програма") == False
assert is_palindrome_rec("") == True