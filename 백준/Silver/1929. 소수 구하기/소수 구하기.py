M,N=map(int, input().split())
p=[True]*(N+1)
p[0]=False
if N>=1:
    p[1]=False
for i in range(2,int(N**0.5)+1):
    if p[i]:
        for j in range(i*i,N+1,i):
            p[j]=False
for i in range(M,N+1):
    if p[i]:
        print(i)