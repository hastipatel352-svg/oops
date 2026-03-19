#key concept of oops
# 1 class
# blue print(design)
#example
#class student:
 #     pass


#2. object
#instant of a class
#s1 = student()
#"class = design, object = real thing"

#3.constructor(__init__)
#automatically runs when object is a created
# class student:
#     def __init__(self, name):
#         self.name = name

# s1 = student("hasti")
# print(s1.name)
# #output
# hasti

#4.self keywords
#refres to current object
# class student:
#     def __init__(self, name): #method with parameter
#         self.name = name

# s1 = student("hasti")
# s2 = student("krishna")
# print(s1.name)
# print(s2.krishna)
# output
#  hasti
# krishna
#self name stored value inside object

#5.method(function inside class)
# class student:
#      def greet(self):
#         print("hello")

# s1 = student() #creating object
# s1.greet()  #cal,ling metrhod

#outpur: hello
#full example 
# class student:
#      def __init__(self, name):
#          self. name = name

#      def greet(self):
#          print(f"hello {self.name}")

# s1 = student("hasti") 
# s1.greet() 

#output:hello hasti

#task 1
# create a class "car" with constructor to instialize "brand"
# and a method "drive" that print "driving {brand}".
# class Car:                          #
#     def __init__(self, brand):      
#           self.name = brand       

#     def greet(self):
#          print(f"Driving {self.name}")
# s1 =Car("Honda")
# s1.greet()
#output:Driving Honda

# class car:
#     def __init__(self,brand,name,model):
#         self.brand=brand
#         self.name=name
#         self.model=model
#     def drive(self):
#             print("f{self.name}is  driving {self.brand} {self.model}")
# car1=car("bmw","hasti","2025")
# car1.drive()

# #task 2
 #Task /create a class employee with constructor ti  initialize
#"first name","lastname","age",and "role" and "salary"
#and a method "work" that
#print "(fisrt name)(last name) is working as (role) with salary(salary)"
# Create a class Employee
# class employee:
#          def __init__(self,firstname,lastname,age,role,salary):
#       self.firstname=firstname
#          self.lastname=lastname
#          self.age=age
#          self.role=role
#          self.salary=salary

#      def work(self):
#          print(f"{self.firstname} {self.lastname} {self.age}is working as {self.role} {self.salary}")

#  emp1 =employee("Hasti", "Dholariya","22","Devloper","500000")

#  emp1.work()

