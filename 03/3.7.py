money = float(input())
percent = float(input())

res = money * (1 + percent / 100) ** 3

print(f"{res:.2f}")
