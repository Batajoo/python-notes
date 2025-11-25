# # class MyClass:
# #     _i = 12345
    
# #     def f(self):
# #         print(self)
# #         return 'hello world'
# # MyClass._i = 123123123123
# # print(MyClass._i)
# # print(MyClass.f)

# # MyClass().f()

# def f1(self, x, y):
#     return min(x, x+y)

# x = 10
# class C:
#     f = f1
#     hero = 100
#     __apple = 10
#     def g(self):
#         print(x)
#         return "hello world"
#     h = g

# print(C().g())
# print(C()._C__apple)

# import dataclasses

# @dataclasses.dataclass
# class Employee:
#     name: str
#     dept: str
#     salary: int

# john = Employee("Joun Doe", "IT", 100000)
# print(john)

# el = [1, 2, 3, 4, 5]
# it = iter(el)
# for _ in range(len(el)):
#     print(next(it))

# class Reverse:
#     def __init__(self, data):
#         self.data = data
#         self.index = len(data)

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index == 0:
#             raise StopIteration
#         self.index = self.index - 1
#         return self.data[self.index]
    
# rev = Reverse("spam")
# its = iter(rev)

# for i in rev:
#     print(i)


# def reverse(data):
#     for i in range(len(data)-1, -1, -1):
#         yield data[i]

# for i in reverse([1,2,3,4]):
#     print(i)

rev = (i for i in range(10, -1, -1))
for i in rev:
    print(i, end=" ")