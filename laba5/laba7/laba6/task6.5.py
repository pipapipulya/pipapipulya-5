import time
import tracemalloc
def quick_sort(a,l,r):
    if l>=r:
        return
    i=l
    j=r
    pivot=a[(l+r)//2]
    while i<=j:
        while a[i]<pivot:
            i+=1
        while a[j]>pivot:
            j-=1
        if i<=j:
            a[i],a[j]=a[j],a[i]
            i+=1
            j-=1
    quick_sort(a,l,j)
    quick_sort(a,i,r)
def elections(lines):
    names=[]
    votes=[]
    size=0
    for line in lines:
        if not line:
            continue
        s=line.split()
        name=s[0]
        v=int(s[1])
        found=False
        for i in range(size):
            if names[i]==name:
                votes[i]+=v
                found=True
                break
        if not found:
            names.append(name)
            votes.append(v)
            size+=1
    if size>1:
        quick_sort(names,0,size-1)
    res=[]
    for i in range(size):
        for j in range(size):
            if names[i]==names[j]:
                res.append((names[i],votes[j]))
                break
    return res
with open('input.txt') as f:
    lines=f.read().splitlines()
tracemalloc.start()
t1=time.perf_counter()
ans=elections(lines)
t2=time.perf_counter()
cur,peak=tracemalloc.get_traced_memory()
tracemalloc.stop()
with open('output.txt','w+') as f:
    for name,v in ans:
        f.write(name+' '+str(v)+'\n')
print(f'Время выполнения: {t2-t1:.6f} сек')
print(f'Текущая память: {cur/1024:.2f} KB')
print(f'Пиковая память: {peak/1024:.2f} KB')
