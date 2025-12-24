# def add(*args):
#     numbers=[]
#     [numbers.append(n) for n in args ]
#     return sum(numbers)
# print(add(5,8,5,4,6,1,2))
def calculation(**kwargs):
    print(kwargs)
    for (key,value) in kwargs.items():
        print(key)
        print(value)


calculation(add=2,muti=3,divi=4)