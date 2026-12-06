N=int(input())
L=list(map(int, input().split()))
left=0
right=N-1
answer=float("inf")
while left<right:
    diff=(L[left]+L[right])
    if diff<0:
        left+=1
    elif diff>0:
        right-=1
    else:
        answer=0
        break
    if abs(diff)<abs(answer):
        answer=diff
print(answer)