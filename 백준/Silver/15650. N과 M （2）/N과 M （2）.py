N,M=map(int, input().split())
from itertools import combinations
items=[i for i in range(1,N+1)]
answer=list(combinations(items,M))
for i in range(len(answer)):
    print(*answer[i])