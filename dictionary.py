mydict = dict()

mydict['shobuj'] = 2
mydict['ifaz'] = 104
mydict['jobayer'] = 101
mydict['ratul'] = 77

for students in mydict:
    print(students,mydict[students])
print("")
for name,roll in mydict.items():
    print(name,roll)
print()

if 'ratul' in mydict:
    print("yes\n")
else:
    print("no\n")

mydict.popitem()

print(mydict)

squared_num = {x:x**2 for x in range(10)}
print(squared_num)

squared_num.clear()
mydict.clear()
print(mydict)