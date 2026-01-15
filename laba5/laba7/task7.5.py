import time
import tracemalloc
def lcs3(a,b,c):
    n=len(a)
    m=len(b)
    l=len(c)
    dp=[[[0]*(l+1) for _ in range(m+1)] for _ in range(n+1)]
    for i in range(1,n+1):
        ai=a[i-1]
        for j in range(1,m+1):
            bj=b[j-1]
            for k in range(1,l+1):
                if ai==bj==c[k-1]:
                    dp[i][j][k]=dp[i-1][j-1][k-1]+1
                else:
                    x=dp[i-1][j][k]
                    y=dp[i][j-1][k]
                    z=dp[i][j][k-1]
                    dp[i][j][k]=x if x>=y and x>=z else (y if y>=z else z)
    return dp[n][m][l]
tracemalloc.start()
t1=time.perf_counter()
with open("input.txt","r") as f:
    n=int(f.readline())
    a=list(map(int,f.readline().split()))
    m=int(f.readline())
    b=list(map(int,f.readline().split()))
    l=int(f.readline())
    c=list(map(int,f.readline().split()))
ans=lcs3(a,b,c)
with open("output.txt","w+") as f:
    f.write(str(ans))
t2=time.perf_counter()
cur,peak=tracemalloc.get_traced_memory()
tracemalloc.stop()
print("Время выполнения:",round(t2-t1,6),"сек")
print("Текущая память:",round(cur/1024,2),"KB")
print("Пиковая память:",round(peak/1024,2),"KB")