m, n = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))

dod = 0
vid = 0
nuli = 0
for i in range(m):
    for j in range(n):
        if a[i][j] > 0:
            dod = dod + 1
        elif a[i][j] < 0:
            vid = vid + 1
        else:
            nuli = nuli + 1

print("додатних", dod, "від'ємних", vid, "нулів", nuli)