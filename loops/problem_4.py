num = int(input())
sum=0

for i in range(1,num+1):
    sum+=i if i%2==0 else 0
print(sum)