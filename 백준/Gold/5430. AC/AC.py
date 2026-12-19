from collections import deque
import sys
input=sys.stdin.readline
T=int(input())
for i in range(T):
    p=input().strip()
    n=int(input())
    s=input().strip()
    if n==0:
        queue=deque()
    else:
        queue=deque(s[1:-1].split(","))
    d=1
    pos=True
    for j in range(len(p)):
        if p[j]=="R":
            d=-d
        else:
            if len(queue)==0:
                print("error")
                pos=False
                break
            if d>0:
                queue.popleft()
            else:
                queue.pop()
    if pos:
        if d<0:
            queue.reverse()
        print("["+",".join(queue)+"]")