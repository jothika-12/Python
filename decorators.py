# def decorator(func):
#     def wrapper():
#         print("before calling function")
#         func()
#         print("after calling function")
#     return wrapper

# @decorator
# def greet():
#     print("hello world")

# greet()

# def decorator_name(func):
#     def wrapper(*args,**kwargs):
#         print("before execution")
#         result=func(*args,**kwargs)
#         print("after execution")
#         return result
#     return wrapper

# @decorator_name
# def add(a,b):
#     return a+b
# print(add(5,3))

# def greet(n):
#     return f"hello, {n}!"

# say=greet
# print(say("john"))

# def apply(f,v):
#     return f(v)

# result=apply(say,"tom")
# print(result)

# def make(f):
#     def mul(x):
#         return x*f
#     return mul
# d=make(2)
# print(d(5))


# def fun(f,x):
#     return f(x)

# def square(x):
#     return x*x

# result=fun(square,5)
# print(result)

# def method_decorator(func):
#     def wrapper(self,*args,**kwargs):
#         print("before ")
#         result=func(self,*args,**kwargs)
#         print("after")
#         return result
#     return wrapper

# class myclass:
#     @method_decorator
#     def hello(self):
#         print("hello")

# obj=myclass()
# obj.hello()

# def fun(cls):
#     cls.class_name=cls.__name__
#     return cls

# @fun
# class person:
#     pass
# print(person.class_name)

class emp:
    amt=1
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    @classmethod
    def set_amt(cls,amount):
        cls.amt=amount

emp.set_amt(1.10)
print(emp.amt)
        