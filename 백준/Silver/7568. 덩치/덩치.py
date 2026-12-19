N=int(input())
d=[]
for i in range(N):
    weight, height=map(int, input().split())
    d.append((weight, height))
answer=[]
for i in range(N):
    rank=1
    for j in range(N):
        if d[j][0]>d[i][0] and d[j][1]>d[i][1]:
            rank+=1
    answer.append(rank)
print(*answer)