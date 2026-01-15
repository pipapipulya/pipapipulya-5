import time
import tracemalloc

with open('input.txt', 'r') as f:
    line = f.readline()
    n = int(line.strip()) if line else 0
    parents = list(map(int, f.readline().split()))
children = [[] for _ in range(n)]
root = 0
for i in range(n):
    p = parents[i]
    if p == -1:
        root = i
    else:
        children[p].append(i)
tracemalloc.start()
t1 = time.perf_counter()
dist = [0] * n
q = [0] * n
head = 0
tail = 0
q[tail] = root
tail += 1
dist[root] = 1
height = 1
while head < tail:
    v = q[head]
    head += 1
    dv = dist[v] + 1
    for u in children[v]:
        dist[u] = dv
        if dv > height:
            height = dv
        q[tail] = u
        tail += 1
t2 = time.perf_counter()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()
with open('output.txt', 'w+') as f:
    f.write(str(height))
print(f"Время выполнения: {t2 - t1:.6f} сек")
print(f"Текущая память: {current / 1024:.2f} KB")
print(f"Пиковая память: {peak / 1024:.2f} KB")


