import time
import tracemalloc
def is_heap(a,n):
    for i in range(n//2):
        left=2*i+1
        if a[i]>a[left]:
            return False
        right=2*i+2
        if right<n and a[i]>a[right]:
            return False
    return True
with open('laba7/input.txt', 'r') as f:
    line=f.readline()
    n=int(line.strip()) if line else 0
    nums=f.readline().split()
    a=[0]*n
    for i in range(n):
        a[i]=int(nums[i])
tracemalloc.start()
t1=time.perf_counter()
ok=is_heap(a,n)
t2=time.perf_counter()
current,peak=tracemalloc.get_traced_memory()
tracemalloc.stop()
with open('laba7/output.txt', 'w+') as f:
    f.write('YES' if ok else 'NO')
print(f"Время выполнения: {t2-t1:.6f} сек")
print(f"Текущая память: {current/1024:.2f} KB")
print(f"Пиковая память: {peak/1024:.2f} KB")
