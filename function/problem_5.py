# def square_of_num(number):
#     return number**2

# number = int(input())
# print(square_of_num(number))

def factorial(num):
    if num == 0 or num==1:
        return 1
    else:
        return num*factorial(num-1)

num = int(input())

print(factorial(num))