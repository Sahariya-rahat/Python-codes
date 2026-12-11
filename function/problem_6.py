# import math

# def area_and_circumference(radius):
#     return math.pi* radius**2,2*math.pi*radius

# num=5
# ans = area_and_circumference(num)
# print("area:" , ans[0] , "circumference" , ans[1])


# def greet(name='rahat'):
#     return "hello " + name 
# print(greet())

# result = lambda x: x**3
# ans=result(3)
# print(ans)

def fun(*args):
    for num in args:
        print(num**2)

fun(1,2,3,4,5)

