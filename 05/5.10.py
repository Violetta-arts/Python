vik = int(input())
stat = input()

if vik < 18:
    print("так")
elif stat == "ж" and vik >= 60:
    print("так")
elif stat == "ч" and vik >= 65:
    print("так")
else:
    print("ні")