from collections import deque
N=int(input())
q=deque()
for i in range(N):
    c=input()
    if c[:3]=="pus":
        q.append(c.split()[1])
    elif c[:3]=="pop":
        if len(q)==0:
            print(-1)
        else:
            print(q.popleft())
    elif c[:3]=="siz":
        print(len(q))
    elif c[:3]=="fro":
        if len(q)==0:
            print(-1)
        else:
            print(q[0])
    elif c[:3]=="bac":
        if len(q)==0:
            print(-1)
        else:
            print(q[-1])
    else:
        if len(q)==0:
            print(1)
        else:
            print(0)