mylist = [314, "chai", "malai", 3.1416, 'green']

for items in mylist:
    print(items)
print()

mydict = {'shobuj':'2','mahdi':'86','ratul':77}

print(mydict['ratul'])

print()

print(mylist[1:3])

mylist[1:3]=['lemon']

print(mylist)

mylist.append('coffee')

if 'coffee' in mylist:
    print("yes")
else:
    print("no")

mylist.pop()

if 'coffee' in mylist:
    print("yes")
else:
    print("no")

mylist.remove('green')

if 'green' in mylist:
    print("yes")
else:
    print("no")

mylist.insert(2,'espresso')
print(mylist)

squared_num = [x**2 for x in range(10)]
print(squared_num)