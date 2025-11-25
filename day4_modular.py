# import math
# import myModules

# print(math.pi)
# print(math.degrees(math.pi))
# print(math.radians(60))

# print(myModules.myFunc(6))
# print(myModules.rem)
# print(myModules.anotherFunc(10))


# text = input("Username: ")
# try:
#     number = int(text)
#     print(number)
# except ValueError:
#     print("Invalid username")


# var = 9
# loop = True

# def func(x):
#     newVar = 7
    
#     if x==5:
#         return var
    
# print(func(5))

# x = 5
# print(type(x))

# class Dog(object):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#         print("nice your made a dog")

#     def speak(self):
#         print("Hi i am", self.name, self.age)
#         print(self)
    
#     def add_weight(self, weight):
#         self.weight = weight

# tim = Dog("Tim", 20)
# tim.speak()
# tim.add_weight(20)
# print(tim.weight)

list = [1,2,3,4] 
print(list)
list.append(6)
tup = (7,8,9)
list.extend(tup)
print(list)
list.insert(0, 0);
list.insert(len(list), 10)
list.insert(5,102)
try:
    list.remove(7)
    list.remove(400)
except ValueError:
    print("Value error occured")
except:
    print("Error occured")
try:
    list.pop(100)
except:
    print("Index error occured")
print(list.pop(5))
print(list)
print(list.pop())
print(list)
# list.clear()
# print(list)
print(list.index(9))

try:
    print(list.index(1, 10, 15))
except ValueError:
    print("ValueError Occured")

list.extend((10,10))
print(list.count(10))

print(list.sort(reverse=True))
print(list)
list.reverse()
print(list)

copyList = list.copy()
print(id(copyList) == id(list[:]))




