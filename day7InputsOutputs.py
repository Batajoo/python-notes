# year = 1003
# event = "hero"
# print(f'Results of the year {year:10} {event:3}')
# print('{:-9} Yes votes {:2.2%}'.format(20303, 2932394839))

# import json

# with open('text.txt', 'wb+') as f:
#     f.write(json.dumps({1:2}).encode())
#     print(f.tell())


# with open('text.txt', 'rb') as f:
#     print(json.loads(f.read()))
    

# with open('newtest.txt','w') as f:
#     json.dump({1:2,3:[12,3,4]}, f)


# with open('newtest.txt','r') as f:
#     print(json.load(f))

# class B(Exception):
#     pass

# class C(B):
#     pass

# class D(C):
#     pass

# for cls in [B, C, D]:
#     try: 
#         raise cls()
#     except D:
#         print("D")
#     except C:
#         print("C")
#     except B:
#         print("B")

# try:
#     raise Exception("hero", "honda")
# except Exception as i:
#     print(type(i))
#     print(i.args)
#     print(i)

#     x, y = i.args
#     print('x =', x)
#     print('y = ', y)

# def this_fails():
#     raise TypeError("h4r")

# try:
#     print("Hi")
#     this_fails()
# except TypeError as err:
#     print("Handling run-time error", err.args[0])
# finally:
#     print("here")

def f():
    errList = [SystemError("wow error system"), TypeError("OOOh noo type error", ExceptionGroup("group2", [
        OSError(2),
        RecursionError(3)
    ]))]
    raise ExceptionGroup("Group exception here",errList)

try: 
    f()
except Exception as e:
    e.add_note("Oeieiei")
    raise
    