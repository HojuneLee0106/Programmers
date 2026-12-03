import heapq
N=int(input())
cards=[]
for i in range(N):
    x=int(input())
    heapq.heappush(cards,x)
answer=0
while len(cards)>1:
    s=(heapq.heappop(cards)+heapq.heappop(cards))
    heapq.heappush(cards,s)
    answer+=s
print(answer)