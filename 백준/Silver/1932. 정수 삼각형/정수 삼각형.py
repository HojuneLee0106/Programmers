n=int(input())
tri=[]
for i in range(n):
    t=list(map(int, input().split()))
    tri.append(t)
dp=[[0 for _ in range(1,i+1)] for i in range(1,n+1)]
dp[0][0]=tri[0][0]
for j in range(1,n):
    for k in range(len(dp[j])):
        if k==0:
            dp[j][k]=(dp[j-1][k]+tri[j][k])
        elif k==len(dp[j])-1:
            dp[j][k]=(dp[k-1][k-1]+tri[j][k])
        else:
            dp[j][k]=max(dp[j-1][k-1]+tri[j][k], dp[j-1][k]+tri[j][k])
print(max(dp[n-1]))