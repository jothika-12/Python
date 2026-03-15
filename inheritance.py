# class Person:
#     def __init__(self,name):
#         self.name=name

# class job:
#     def __init__(self,salary):
#         self.salary=salary

# class Employee(Person,job):
#     def __init__(self, name,salary):
#         Person.__init__(self,name)
#         job.__init__(self,salary)
        

#     def show(self):
#         print(self.name," earns ",self.salary)

# emp=Employee("aaaa",50000)
# emp.show()

# class Person:
#     def __init__(self,name):
#         self.name=name

# class employee(Person):
#     def show(self):
#         print(self.name)

# class Manager(employee):
#     def dept(self,dept):
#         print(self.name,"manages",dept)

# m=Manager("aaa")
# m.show()
# m.dept("HR")
        
# class Person:
#     def __init__(self,name):
#         self.name=name

# class employee(Person):
#     def role(self):
#         print(self.name,"is an employee")

# class Intern(Person):
#     def role(self):
#         print(self.name,"is an intern")
        
# emp=employee("david")
# emp.role()

# i=Intern("john")
# i.role()

# class Person:
#     def __init__(self,name):
#         self.name=name

# class employee(Person):
#     def role(self):
#         print(self.name,"is an employee")

# class project:
#     def __init__(self,project_name):
#         self.project_name=project_name

# class TL(employee,project):
#     def __init__(self, name,project_name):
#         employee.__init__(self,name)
#         project.__init__(self,project_name)
    
#     def details(self):
#         print(self.name,"leads project",self.project_name)

# lead=TL("aaaa","AI")
# lead.role()
# lead.details()

class animal():
    def __init__(self,name):
        self.name=name
    def info(self):
        print(self.name)

class Dog(animal):
    def __init__(self, name,breed):
        super().__init__(name)   
        self.breed=breed  
         