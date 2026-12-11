# import os
# print(os.getcwd())                 # where Python is looking
# print(os.listdir())                # what it can see there
# print(os.path.exists("input.txt"))
f=open('input.txt','r')
ln=open('output.txt','w')

while True:
    line = f.readline()
    if not line:                                          
        break

    a,b,c=(line.split(',')[0],line.split(',')[1],line.split(',')[2])
    a=int(a)*2
    b=int(b)*2
    c=int(c)*2
    print(a,b,c)
    a=str(a)+' '
    b=str(b)+' '
    c=str(c)+' '
    ln.writelines([a,b,c,'\n'])
    # ln.writelines("\n")

f.close()





