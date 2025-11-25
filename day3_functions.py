# def defArgs(prompt, retries=4, reminder="This is a reminder"):
#     print(prompt, retries, reminder)

# defArgs("wow")


# temp = {"hero": 1, "villan": 2}

# def addInList(value, List=None):
#     if(List == None):
#         List = []
#     List.append(value)
#     return List


# addInList(2)
# addInList(3)
# print(addInList(4))

# def parrot(voltage, state="a stiff", action='voom', type="Norwegain Blue"):
#     print(voltage, state, action, type)


# parrot()
# parrot(voltage=10, 12)

# def cheese_shop(kind, *args, **kwgs):
#     print(kind)
#     print(args)
#     print(kwgs)
#     for i in range(len(args)):
#         print(args[i])
    
#     for i,j in kwgs.items():
#         print(i,j)

# cheese_shop("chese", "paneer", "tomato", water="clear", dish="momo")

# def f(pos1, pos2, /, pos3, pos4, *, pos5, pos6):
#     print(pos1, pos2, pos3, pos4, pos5, pos6)

# def f2(*pos1):
#     print(pos1)

# # f(1,2,3,pos4=4,pos5=5, pos6=6)

# f2(1,2,3,4)

# def foo(name, **kwds):
#     return 'name' in kwds

# print(foo(1, **{"name":"hi"}))

def make(n:str)->int:
    """This is just a document string
    
    this function does literally nothing
    """
    return lambda x: x+n

f = make(2)
print(f(3))
print(make.__doc__)
print(make.__annotations__)