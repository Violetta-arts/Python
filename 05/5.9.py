ves = int(input())
klas = input()

if klas == "econom":
    if ves > 20:
        print((ves - 20) * 15)
    else:
        print(0)
else:
    if ves > 30:
        print((ves - 30) * 15)
    else:
        print(0)