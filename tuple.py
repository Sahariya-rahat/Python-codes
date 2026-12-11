tea_types = ('black','green','oolong','gray')

print(tea_types)
print(tea_types[-1] + '\n')

# tea_types.append('malai') cannot append, tuples are immutable

if 'green' in tea_types:
    print('i have green tea\n')

print(tea_types.count('green'))

print(tea_types)

(b,g,o,g) = tea_types

print(b,g,o,g)