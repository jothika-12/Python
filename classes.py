# class Dog:
#     sound="bark"

# dog1=Dog()
# print(dog1.sound)

# class person:
#     def __init__(self,no,name="aaa",age=1):
#         self.name=name
#         self.age=age
#         self.no=no
# p1=person(1)
# p2=person(1,"bbb",20)
# print(p1.no,p1.name,p1.age)
# print(p2.no,p2.name,p2.age)

# class car:
#     def __init__(self,model,color):
#         self.model=model
#         self.color=color
    
#     def show(self):
#         print(self.model)
#         print(self.color)
# audi=car("audi a1","blue")
# ferrari=car("ferrari 488","green")
# audi.show()
# # ferrari.show()

# class dog:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
        
#     def __str__(self):
#         return f"{self.name}is{self.age} years old"
# dog1=dog("tom",12)
# dog2=dog("jerry",10)
# print(dog1)
# print(dog2)

# class dog:
#     species="canine"

#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

# dog1=dog("tom",12)
# dog2=dog("jerry",10)

# print(dog1.species)
# print(dog1.name)
# print(dog1.age)

# dog1.name="max"
# print(dog1.name)

# dog.species="feline"
# print(dog1.species)
# print(dog2.species)

# class example:
#     def __init__(self):
#         self._age=0

#     def get_age(self):
#         print("getter")
#         return self._age
    
#     def set_age(self,x):
#         print("setter")
#         self._age=x
    
#     def del_age(self):
#         del self._age

#     age=property(get_age,set_age,del_age)
# eg=example()
# eg.age=21
# print(eg.age)

class dog:
    @staticmethod
    def info():
        print("dog is a animal")
    
    @classmethod
    def count(cls):
        print("there are many dogs",cls)

dog1=dog()
dog.info()
dog.count()     