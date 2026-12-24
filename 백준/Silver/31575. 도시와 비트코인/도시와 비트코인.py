from collections import deque
N,M=map(int,input().split())
city=[]
for _ in range(M):
    r=list(map(int, input().split()))
    city.append(r)
x=0
y=0
city[y][x]=0
dx=[1,0]
dy=[0,1]
queue=deque()
queue.append((x,y))
pos=False
while queue:
    lx,ly=queue.popleft()
    if lx==N-1 and ly==M-1:
        pos=True
        break
    for i in range(2):
        if lx+dx[i]<N and ly+dy[i]<M and city[ly+dy[i]][lx+dx[i]]==1:
            city[ly+dy[i]][lx+dx[i]]=0
            queue.append((lx+dx[i],ly+dy[i]))
if pos:
    print("Yes")
else:
    print("No")