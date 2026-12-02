arr = [2, 7, 11, 15]
target = 9

d = {}

for i in range(len(arr)):
    need = target - arr[i]

    if need in d:
        print(d[need], i)
        break
    elif need not in d:
        print("no matches")

    d[arr[i]] = i