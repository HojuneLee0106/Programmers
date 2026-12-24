from itertools import permutations
N,M=map(int,input().split())
items=list(map(int,input().split()))
items.sort()
answer=list(permutations(items, M))
for i in range(len(answer)):
    print(*answer[i])