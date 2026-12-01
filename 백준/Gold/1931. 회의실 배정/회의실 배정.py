N=int(input())
meeting=[]
answer=0
for i in range(N):
    s,e=map(int,input().split())
    meeting.append((s,e))
meeting.sort(key=lambda x:(x[1],x[0]))
end=0
for x,y in meeting:
    if x>=end:
        end=y
        answer+=1
print(answer)