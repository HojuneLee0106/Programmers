N=int(input())
name=set()
for i in range(N):
    c=input()
    name.add(c)
n=list(name)
n.sort(key=lambda x:(len(x),x))
print(*n,sep="\n")