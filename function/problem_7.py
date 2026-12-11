# def fun(**kwargs):
#     for key,val in kwargs.items():
#         print(f"{key}:{val}")
#     print('\n')

# fun(name="shaktimaan",power="lazer")
# fun(name="shaktimaan")
# fun(name="shaktimaan",power="laser",enemy="dr jackaal")

def even_generator(num):
    for i in range(2,num+1,2):
        yield i

for num in even_generator(20):
    print(num)