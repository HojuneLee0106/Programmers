from collections import deque
N=int(input())
graph=[[] for _ in range(N)]
answer=[[0 for _ in range(N)] for _ in range(N)]
for i in range(N):
    p=list(map(int, input().split()))
    for j in range(N):
        if i==j:
            continue
        if p[j]==1:
            graph[i].append(j)
queue=deque()
for i in range(N):
    queue.append(i)
    while queue:
        c=queue.popleft()
        for j in range(len(graph[c])):
            if answer[i][graph[c][j]]==0:
                answer[i][graph[c][j]]=1
                queue.append(graph[c][j])
for i in range(N):
    print(*answer[i])