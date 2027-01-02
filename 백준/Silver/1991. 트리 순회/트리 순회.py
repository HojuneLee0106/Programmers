N=int(input())
tree={}
visited={}
for i in range(N):
    p, l, r=input().split()
    tree[p]=[l,r]
    visited[p]=False
def front(start, visit):
    if start==".":
        return
    if visit[start]==False:
        print(start,end="")
        visit[start]=True
        for j in range(2):
            front(tree[start][j],visit)
def mid(start,visit):
    if start==".":
        return
    if tree[start][0]!="." or tree[start][1]!=".":
        mid(tree[start][0],visit)
        print(start,end="")
        mid(tree[start][1],visit)
        visit[start]=True
    elif tree[start][0]=="." and tree[start][1]==".":
        print(start,end="")
def last(start,visit):
    if start==".":
        return
    if tree[start][0]!="." or tree[start][1]!=".":
        last(tree[start][0],visit)
        last(tree[start][1],visit)
        print(start,end="")
    elif tree[start][0]=="." and tree[start][1]==".":
        print(start,end="")
front("A",visited)
print()
mid("A",visited)
print()
last("A",visited)