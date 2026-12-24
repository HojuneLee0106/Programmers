from itertools import combinations_with_replacement
N,M=map(int,input().split())
items=[i for i in range(1,N+1)]
answer=list(combinations_with_replacement(items,M))
for i in range(len(answer)):
    print(*answer[i])