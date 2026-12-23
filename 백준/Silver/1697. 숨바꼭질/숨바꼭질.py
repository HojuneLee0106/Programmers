from collections import deque
N,K=map(int, input().split())
queue=deque()
MAX=100000
visited=[0]*(MAX+1)
queue.append((N,0))
visited[N]=1
pos=True
while queue:
    l,t=queue.popleft()
    if l==K:
        print(t)
        break
    for nxt in (2*l,l-1,l+1):
        if 0<=nxt<=MAX and visited[nxt]==0:
            visited[nxt]=1
            queue.append((nxt,t+1))