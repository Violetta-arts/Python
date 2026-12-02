shop1 = {"хліб": 25, "молоко": 30}
shop2 = {"хліб": 23, "сир": 90}

k1 = set(shop1.keys())
k2 = set(shop2.keys())

common = k1 & k2
only1 = k1 - k2
only2 = k2 - k1

print("Спільні товари:")
for item in common:
    price = min(shop1[item], shop2[item])
    print(f"  {item} (найдешевше {price})")

print("Лише в 1 магазині:", only1)
print("Лише в 2 магазині:", only2)
print("Структура: dict для цін і set для операцій над ключами товарів, складність: O(n + m).")