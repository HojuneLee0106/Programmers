M, N=map(int, input().split())
length=list(map(int, input().split()))
low=1
high=max(length)
answer=0
while low<=high:
    mid=(low+high)//2
    if sum(s//mid for s in length)>=M:
        answer=mid
        low=mid+1
    else:
        high=mid-1
print(answer)