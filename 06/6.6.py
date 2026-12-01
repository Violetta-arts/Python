n = int(input())

if n == 1:
    print("ні просте, ні складене")
else:
    k = 0
    d = 2
    while d * d <= n:
        if n % d == 0:
            k = k + 1
        d = d + 1
    if k == 0:
        print("просте")
    else:
        print("складене")