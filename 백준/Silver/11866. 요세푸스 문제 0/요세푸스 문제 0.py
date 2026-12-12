N,K=map(int, input().split())
p=[i for i in range(1,N+1)]
current=K-1
answer=[]
while p:
    answer.append(p.pop(current))
    l=len(p)
    current+=(K-1)
    if l==0:
        break
    else:
        current%=l
print("<"+", ".join(map(str,answer))+">")