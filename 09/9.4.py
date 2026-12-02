m, n = map(int, input().split())
a = []
for i in range(n):
    a.append(list(map(int, input().split())))

golovna = 0
pobichna = 0
for i in range(n):
    golovna = golovna + a[i][i]
    pobichna = pobichna + a[i][n - 1 - i]

print("головна =", golovna, ", побічна =", pobichna)