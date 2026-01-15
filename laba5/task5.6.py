import time
import tracemalloc
def sift_up(hval,hid,pos,i):
    while i>1:
        p=i//2
        if hval[i]<hval[p] or (hval[i]==hval[p] and hid[i]<hid[p]):
            hval[i],hval[p]=hval[p],hval[i]
            hid[i],hid[p]=hid[p],hid[i]
            pos[hid[i]]=i
            pos[hid[p]]=p
            i=p
        else:
            break
def sift_down(hval,hid,pos,size,i):
    while True:
        l=i*2
        r=l+1
        smallest=i
        if l<=size:
            if hval[l]<hval[smallest] or (hval[l]==hval[smallest] and hid[l]<hid[smallest]):
                smallest=l
        if r<=size:
            if hval[r]<hval[smallest] or (hval[r]==hval[smallest] and hid[r]<hid[smallest]):
                smallest=r
        if smallest!=i:
            hval[i],hval[smallest]=hval[smallest],hval[i]
            hid[i],hid[smallest]=hid[smallest],hid[i]
            pos[hid[i]]=i
            pos[hid[smallest]]=smallest
            i=smallest
        else:
            break
def push(hval,hid,pos,size,x,idx):
    size+=1
    hval[size]=x
    hid[size]=idx
    pos[idx]=size
    sift_up(hval,hid,pos,size)
    return size
def extract_min(hval,hid,pos,size):
    if size==0:
        return None,size
    res=hval[1]
    pos[hid[1]]=0
    if size==1:
        return res,0
    hval[1]=hval[size]
    hid[1]=hid[size]
    pos[hid[1]]=1
    size-=1
    sift_down(hval,hid,pos,size,1)
    return res,size

def decrease_key(hval,hid,pos,idx,new_val):
    i=pos[idx]
    hval[i]=new_val
    sift_up(hval,hid,pos,i)
with open('input.txt','r') as f:
    line=f.readline()
    n=int(line.strip()) if line else 0
    hval=[0]*(n+5)
    hid=[0]*(n+5)
    pos=[0]*(n+5)
    size=0
    out=[]
    tracemalloc.start()
    t1=time.perf_counter()
    for op_num in range(1,n+1):
        s=f.readline()
        if not s:
            break
        parts=s.split()
        if not parts:
            continue
        if parts[0]=='A':
            x=int(parts[1])
            size=push(hval,hid,pos,size,x,op_num)
        elif parts[0]=='X':
            val,size=extract_min(hval,hid,pos,size)
            if val is None:
                out.append('*')
            else:
                out.append(str(val))
        else:
            i=int(parts[1])
            y=int(parts[2])
            decrease_key(hval,hid,pos,i,y)
t2=time.perf_counter()
current,peak=tracemalloc.get_traced_memory()
tracemalloc.stop()
with open('output.txt','w+') as f:
    f.write('\n'.join(out))
print(f"Время выполнения: {t2-t1:.6f} сек")
print(f"Текущая память: {current/1024:.2f} KB")
print(f"Пиковая память: {peak/1024:.2f} KB")
