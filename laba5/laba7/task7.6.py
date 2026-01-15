import bisect

with open("input.txt", "r") as f:
    n = int(f.readline())
    a = list(map(int, f.readline().split()))

d = []
pos = []
prev = [-1] * n
idx = []

for i in range(n):
    x = a[i]
    j = bisect.bisect_left(d, x)
    if j == len(d):
        d.append(x)
        idx.append(i)
    else:
        d[j] = x
        idx[j] = i
    pos.append(idx[j])
    if j > 0:
        prev[i] = idx[j - 1]

k = idx[-1]
ans = []
while k != -1:
    ans.append(a[k])
    k = prev[k]

ans.reverse()

with open("output.txt", "w") as f:
    f.write(str(len(ans)) + "\n")
    f.write(" ".join(map(str, ans)))
