N,K=map(int,input().split())
coin=[]
for i in range(N):
    c=int(input())
    coin.append(c)
coin.sort(reverse=True)
answer=0
start=0
while K:
    if coin[start]<=K:
        answer+=(K//coin[start])
        K%=coin[start]
        start+=1
    else:
        start+=1
print(answer)