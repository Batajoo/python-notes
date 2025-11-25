# fruits = ['apple', 'pear', 3, 19, True, 3.20]

# print(fruits[4])
# print(fruits)
# fruits.append('strawberry')
# print(fruits)

# position = (2,3)
# color = (233,233,233)
# print(type(color))
# print(position[1])

# fruits = ['apples','pears','strawberrys']

# for fruit in fruits:
#     if fruit == 'pears':
#         print(fruit)
#     else:
#         print("not a pear")

# for x in range(len(fruits)):
#     if fruits[x] == 'pears':
#         print(fruits[x])
#     else:
#         print("not a pear")

# print(type(range(4)))

# text = input("Input a word: ")
# print(text.strip())
# print(len(text))
# print(text.lower())
# print(text.upper())
# print(text.lower().split("."))

# text = "hi how are you"
# print(text[::2])
# lists = [1,2,3]
# strList = ['hero', 'demon']

# strList[1:1] = ['villan']
# print(lists)
# print(strList)

# def addTwo(x):
#     return x+2

# def substractTwo(number):
#     return number - 2

# print(addTwo(10))

# file = open('text.txt', 'r')
# f = file.readlines()
# print(f)

# newList = []

# # for line in f:
# #     if line[-1] == '\n':
# #         newList.append(line[:-1])
# #     else:
# #         newList.append(line)

# for line in f:
#     newList.append(line.strip())
# print(newList)

# file = open('text.txt', 'w')

# file.write("I am learning how to write to a file\nwhat is this")

# file.close()

# file1 = open('text.txt', 'r')
# f1Data = file1.readlines()
# file1.close()

# file2 = open('copy.txt', 'w')
# for line in f1Data:
#     file2.write(line)
# file2.close()

# string = 'hello'
# print(string.find("e"))
# print(string.count("l"))
# print("l" in str


# users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# for user, status in users.items():
#     print(user, status)


# for n in range(2, 10):
#     for x in range(2, n):
#         if n % x == 0:
#             print(f"{n} equals {x} * {n // x}")
#             break

# for num in range(2, 10):
#     if num % 2 == 0:
#         print("even")
#         continue
#     print("odd")

# for n in range(2, 10):
#     for x in range(2, n):
#         if n % x == 0:
#             print(n, 'equals ', x , "*", n//x)
#             break
#     else:
#         print(n, "is a prime number")


# def hello():
#     pass


# def hello():
#     ...

# var = 100

# match var:
#     case 100:
#         print("1")
#     case 200: 
#         print("20")
#     case _:
#         print("default case")


# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y


# def where_is(point):
#     match point: 
#         case Point(x=0, y=0):
#             print("Origin")
#         case Point(x=0, y=y):
#             print(f"Y={y}")
#         case Point(x=x, y=0):
#             print(f"X={x}")
#         case Point():
#             print("Somewhere else")
#         case _:
#             print("Not a point")

# newPoint = Point(20,0)
# where_is(newPoint)

# print(Point(1,0)==Point(1,0))

# class Point: 
#     __match_args__ = ('x', 'y')
#     def __init__(self, x, y):
#         self.x = x 
#         self.y = y

# match points:
#     case[]:
#         print("No points")
#     case[]

# val = 20

# match val:
#     case _ if val < 10:
#         print("Smaller than 10")
#     case 10 if val == 10:
#         print("10")
#     case _ if val > 10:
#         print("Greater than 10")
#     case _:
#         print("Invalid")


# from enum import Enum, auto

# class Color(Enum):
#     RED = auto()
#     GREEN = auto()
#     BlUE = auto()

# temp = Color.BlUE

# match temp:
#     case Color.RED:
#         print("This is red")
#     case Color.BlUE:
#         print("This is blue")
#     case Color.GREEN:
#         print("This is green")
#     case _:
#         print("Invalid")


# def fib(n):
#     a,b = 0,1
#     while a < n:
#         print(a, end=" ")
#         a, b = b, a+b

#     print()

# fib(2000)

# x=30
# def encl():
#     y = 20
#     x = 20
#     def inn():
#         nonlocal y
#         global x
#         x = 10
#         print(x)
#     inn()
#     print(x)

# encl()
# print(x)

# def addTwo(num):
#     print(num + 2)


# def temp(func):
#     func(2)
#     print(id(func))

# temp(addTwo)
# print(id(addTwo))
# print(type(addTwo(2)))

# def ask_this(prompt, dataType=4, reminder="Please try again!"):
#     while True:
#         reply = input(prompt)


i = 5

def f(arg=i):
    print(arg)

i = 6
f()