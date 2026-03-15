from abc import ABC,abstractmethod

# class greet(ABC):
#     @abstractmethod
#     def hello(self):
#         pass
# class eng(greet):
#     def hello(self):
#         return "hello"

# g=eng()
# print(g.hello())

class animal(ABC):
    # @property
    @abstractmethod
    def species(self):
        pass

# class dog(animal):
#     @property
#     def species(self):
#         return "canine"

# d=dog()
# print(dog.species)

a=animal()