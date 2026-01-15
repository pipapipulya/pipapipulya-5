import time
import tracemalloc
def matches(pattern,s):
    n=len(pattern)
    m=len(s)
    i=j=0
    star=-1
    match_pos=0
    while j<m:
        if i<n and (pattern[i]==s[j] or pattern[i]=='?'):
            i+=1
            j+=1
        elif i<n and pattern[i]=='*':
            star=i
            match_pos=j
            i+=1
        elif star!=-1:
            i=star+1
            match_pos+=1
            j=match_pos%
        else:
            return False
    while i<n and pattern[i]=='*':
        i+=1
    return i==n
def main():
    tracemalloc.start()
    t1=time.perf_counter()
    with open('input.txt','r') as f:
        pattern=f.readline().rstrip('\n').rstrip('\r')
        line=f.readline()
        if not line:
            s=''
        else:
            s=line.rstrip('\n').rstrip('\r')
    res='YES' if matches(pattern,s) else 'NO'
    with open('output.txt','w') as f:
        f.write(res)
    t2=time.perf_counter()
    cur,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print("Время выполнения:",round(t2-t1,6),"сек")
    print("Текущая память:",cur/1024,"KB")
    print("Пиковая память:",peak/1024,"KB")
if __name__=='__main__':
    main()