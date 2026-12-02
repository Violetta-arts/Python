a = list(map(int, input().split()))

dod = 0
vid = 0
nuli = 0

for x in a:
    if x > 0:
        dod = dod + 1
    elif x < 0:
        vid = vid + 1
    else:
        nuli = nuli + 1

print("додатних", dod, "від'ємних", vid, "нулів", nuli)