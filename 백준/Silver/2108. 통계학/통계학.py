import sys
input = sys.stdin.readline
N=int(input())
numbers=[]
dic={}
for i in range(N):
    x=int(input())
    numbers.append(x)
    dic[x]=dic.get(x,0)+1
numbers.sort()
print(round(sum(numbers)/N))
print(numbers[N//2])
mx=max(dic.values())
modes=sorted(k for k,v in dic.items() if v==mx)
if len(modes)>1:
    print(modes[1])
else:
    print(modes[0])
print(numbers[-1]-numbers[0])