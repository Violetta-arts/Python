def is_anagram(s1, s2):
    d1 = {}
    for c in s1.lower():
        if c != " ":
            d1[c] = d1.get(c, 0) + 1

    d2 = {}
    for c in s2.lower():
        if c != " ":
            d2[c] = d2.get(c, 0) + 1

    return d1 == d2


if is_anagram("кіт", "тік"):
    print("кіт / тік -> так")
else:
    print("кіт / тік -> ні")

if is_anagram("кіт", "кит"):
    print("кіт / кит -> так")
else:
    print("кіт / кит -> ні")

print("Структура: два частотні словники dict (порівняння частот літер), складність: O(n + m).")