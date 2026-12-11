t = int(input())

count = 1
while count<= t:

    name = input()
    n=len(name)

    if n<= 10:
        print(name)
    else:
        print(name[0]+str(n-2)+name[-1])

    count+=1