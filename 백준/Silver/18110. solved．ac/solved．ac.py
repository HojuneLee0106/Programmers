import sys
input=sys.stdin.readline
n=int(input())
score=[]
if n==0:
    print(0)
else:
    for i in range(n):
        d=int(input())
        score.append(d)
    score.sort()
    r=int(n*15+50)//100
    answer=0
    for i in range(r,n-r):
        answer+=score[i]
    answer=int(answer/(n-2*r)+0.5)
    print(answer)