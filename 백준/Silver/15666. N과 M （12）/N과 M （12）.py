from itertools import combinations_with_replacement
N, M=map(int, input().split())
A=list(map(int, input().split()))
A.sort()
answer=set(combinations_with_replacement(A,M))
for p in sorted(answer):
    print(*p)