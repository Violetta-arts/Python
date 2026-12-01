m = int(input())

if m < 1 or m > 12:
    print("помилка")
elif m == 12 or m == 1 or m == 2:
    print("зима")
elif m <= 5:
    print("весна")
elif m <= 8:
    print("літо")
else:
    print("осінь")