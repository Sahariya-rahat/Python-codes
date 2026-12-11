arr=[]
count=0

for _ in range(10):
    x=int(input())
    arr.append(x)

for items in arr:
    count+=1 if items>0 else 0

print(count)