import time
import tracemalloc
def count_pairs(n,k,s,good):
    cnt=[0]*26
    res=0
    for i in range(n-1,-1,-1):
        x=ord(s[i])-97
        row=good[x]
        for y in range(26):
            if row[y]:
                res+=cnt[y]
        cnt[x]+=1
    return res
with open('input.txt') as f:
    a=f.readline().split()
    n=int(a[0])
    k=int(a[1])
    s=f.readline().strip()
    good=[[False]*26 for _ in range(26)]
    for _ in range(k):
        pair=f.readline().strip()
        if pair:
            ia=ord(pair[0])-97
            ib=ord(pair[1])-97
            good[ia][ib]=True
tracemalloc.start()
t1=time.perf_counter()
ans=count_pairs(n,k,s,good)
t2=time.perf_counter()
cur,peak=tracemalloc.get_traced_memory()
tracemalloc.stop()
with open('output.txt','w+') as f:
    f.write(str(ans))
print(f'Время выполнения: {t2-t1:.6f} сек')
print(f'Текущая память: {cur/1024:.2f} KB')
print(f'Пиковая память: {peak/1024:.2f} KB')