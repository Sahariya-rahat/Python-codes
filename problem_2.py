age = int(input())
day = input()
day=day.lower()

price = 12 if age>=18 else 8
price-= 2 if day=='wednesday' else 0

print(price)

# if age>= 18:
#     if day=='wednesday':
#         print(10)
#     else:
#         print(12)
# else:
#     if day=='wednesday':
#         print(6)
#     else:
#         print(8)