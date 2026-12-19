N=int(input())
matrix=[]
for i in range(N):
    x,y=map(int, input().split())
    matrix.append((x,y))
matrix.sort(key= lambda x: (x[0],x[1]))
for j in range(N):
    print(*matrix[j])