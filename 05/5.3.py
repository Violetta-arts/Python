year = int(input())

if year % 400 == 0:
    print("так")
elif year % 100 == 0:
    print("ні")
elif year % 4 == 0:
    print("так")
else:
    print("ні")