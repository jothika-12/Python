# def fun():
#     print("welcome")
# fun()

# def evenodd(x):
#     if(x%2==0):
#         print("even")
#     else:
#         return "odd"
    
# print(evenodd(16))

# def func(x,y=50):
#     print(x)
#     print(y)
# func(10)

# def student(name,age):
#     print(name,age)

# student(name='xxx',age=20)

# def stud(name,age):
#     print("hi i am ",name)
#     print("age is ",age)
# stud("xxxx",20)
# stud(20,"xxx")

# def f1():
#     s='i love python'
#     def f2():
#         print(s)
#     f2()

# f1()

# s='python'
# s1=lambda func:func.upper()
# print(s1(s))

# n=lambda x:"Positive" if x > 0 else "Negative" if x < 0 else "Zero"
# print(n(0))

# l=[lambda arg= x: arg*10 for x in range(1,5)]
# for i in l:
#     print(i())

# c=lambda x,y:(x+y,x*y)
# result=c(3,4)
# print(result)

# a=[1,2,3,4]
# b=map(lambda x:x*2,a)
# print(list(b))

# from functools import reduce
# a=[1,2,3,4]
# b=reduce(lambda x,y:x*y,a)
# print(b)

# def start(w):
#     return w.startswith("a")
# li=["apple",'banana','avocado','cherry','apricot']
# result=filter(start,li)
# print(list(result))

# a=[1,2,3,4,5,6]
# b=filter(lambda x:x%2==0,a)
# print(list(b))

# def add(a,b):
#     return a+b
# def is_true(a):
#     return bool(a)

# res=add(2,3)
# print(res)
# res=is_true(2>5)
# print(res)

# def func(x):
#     x[0]=20
# l=[10,11,12,13]
# func(l)
# print(l)
# def fun(x):
#     x=20
# a=10
# fun(a)
# print(a)

def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))