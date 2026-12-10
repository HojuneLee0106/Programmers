T=int(input())
answer=[]
for i in range(T):
    N=int(input())
    MBTI=input().split()
    if N>32:
        print(0)
        continue
    s=12
    for a in range(N):
        for b in range(a+1,N):
            for c in range(b+1,N):
                d=0
                for j in range(4):
                    if MBTI[a][j]!=MBTI[b][j]:
                        d+=1
                    if MBTI[b][j]!=MBTI[c][j]:
                        d+=1
                    if MBTI[a][j]!=MBTI[c][j]:
                        d+=1
                s=min(s,d)
    print(s)