# class calc:
#     def multiply(self,a=1,b=1,*args):
#         result=a*b
#         for num in args:
#             result*=num
#         return result
# c=calc()
# print(c.multiply())
# print(c.multiply(5))
# print(c.multiply(2,3))
# print(c.multiply(2,3,4))


# class Animal:
#     def sound(self):
#         return "some sounds"

# class dog(Animal):
#     def sound(self):
#         return "bark"
    
# class cat(Animal):
#     def sound(self):
#         return "meow"

# animals=[dog(),cat(),Animal()]
# for animal in animals:
#     print(animal.sound())

# print(len("hello"))
# print(len([1,2,3]))

# print(max(1,2,3))
# print(max("a","z","m"))

class pen:
    def use(self):
        return "wriying"

class eraser:
    def use(self):
        return "erasing"

def performance(tool):
    print(tool.use())

performance(pen())
performance(eraser())

