N,M=map(int, input().split())
chess=[]
answer=float("inf")
for _ in range(N):
    b=input()
    chess.append(b)
for i in range(N-7):
    for j in range(M-7):
        for first in ("B","W"):
            if first=="B":
                other="W"
            else:
                other="B"
            s=0
            for x in range(8):
                for y in range(8):
                    if (x+y)%2==0:
                        ex=first
                    else:
                        ex=other
                    if chess[i+y][j+x]!=ex:
                        s+=1
            answer=min(answer,s)
print(answer)