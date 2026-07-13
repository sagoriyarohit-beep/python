# #primitive approach
# a = 121 
# rev = 0 
# copy = a 
# while a > 0:
#     rev = rev *10 + a % 10
#     a = a //10 

# if rev == copy :
#     print("pallindrome")
# else:
#     print("not a palidrome")


# def palindrome_checker(a):
#     rev = 0 
#     copy = a 
#     while a > 0:
#         rev = rev *10 + a % 10
#         a = a //10 

#     if rev == copy :
#         print("pallindrome")
#     else:
#         print("not a palidrome")

# palindrome_checker(121)
# palindrome_checker(343)
# def hello():
#      print("how are you ")

# hello()

#when you run your code you always initialize your 
#class
# class Factory:
#     print("hello how are you ")

# Factory()
# Factory() #-> this will not run your code inside class
# Factory()
# Factory()


# class Animal:
#     #attributes 
#     name = "long_neck" #a variable defined inside a class is an attribute

#     #method 
#     def speak(): #a function defined inside a class is a method 
#         print("hello I am Giraffe")


# print(Animal.name) #calling an attribute

# Animal.speak() # calling a method 


#creating an object 

# class Animal:
#     name = "bear"

#     def speak(a):
#         print("bear is roaring")

# #this is how you create an object 
# obj = Animal()
# obj2 = Animal()

# #object has all the powers of its class
# print(obj.name) #objects can also access attributes and methods 
# obj.speak() # here we will send one argument by default
# print(obj2.name)



#constructor function 
#whenever you call a class this function will run
# class Bag_factory:
#     def __init__(self): #self will capture the location of objects
#                         # or your class itself
#         print(self)
#         print("how are you")

# obj = Bag_factory()
# Bag_factory()


# class Animal:
#     name = "lion" #attribute

#     def speak(self): #method
#         print(self)
#         print(f"{Animal.name} roars")

# obj = Animal() #obj becomes the object
# print(obj.name)
# obj.speak()

# class Bag_factory:
#     def __init__(self,material,zips,pockets):
#         self.material = material 
#         self.zips = zips 
#         self.pockets = pockets 
    
#     def showdetails(self):
#         print("your bag details are ")
#         print("Material is ",self.material)
#         print("total zips are ",self.zips)
#         print("total pockets are ",self.pockets)

# campus = Bag_factory("leather",2,4)
# Hrx = Bag_factory("parachute",3,3)

# campus.showdetails()


#types of attribute and methods 


# class Regestration:
#     school_name = "Sheryians" #class attribute

#     def __init__(self,name,age,email,number):
#         self.name = name #object attribute / instance attribute
#         self.age = age 
#         self.email = email 
#         self.number = number 
    
#     #object method /instance method
#     def details(self): #self will have object location 
#         print("I will not tell you any detail")

#     @classmethod
#     def register(cls): #cls will take class location
#         print("you have accessed the class location")
    
#     #static method 
#     @staticmethod
#     def hello():
#         print("no location is sent")


# Create a Student class to register students for
#  Class 10 and Class 12.
# Requirements:

# The class should have a constructor 
# (__init__) that accepts:

# name
# age
# student_class (value should be either 10 or 12)


# Age constraint: A student cannot be registered if 
# their age is above 20 years
# for both Class 10 and Class 12. If the age 
# exceeds 20, the object should not 
# be treated as successfully registered; 
# instead print a message like:
# "Registration Failed: <name> 
# is not eligible (age above 20)"

# If the age is valid (20 or below), 
# print a success message like:
# "<name> registered successfully in 
# Class <student_class>"
# Add a method display_details() 
# that prints the student's name, age, and class.
# Create at least 3 student objects 
# to test the system 
    
#Keep a running count of how many students were
#  successfully 
#registered vs. rejected, using a class attribute, 
# and print the totals at the end.


# class register:
#     total_students = 0 #class attribute
#     def __init__(self,name , age ,student_class):
#         self.name = name #object attribute
#         self.age = age 
#         self.cls = student_class
#         self.registered = False

#         if self.age > 20:
#             print(f"Regestration Failed : {self.name}")
#         else:
#             self.registered = True
#             register.total_students += 1 
#             print(f"registration Successful : {self.name}")
    
    
#     def show_details(self): #object method
#         if self.registered:
#             print(f"total students - {register.total_students}")
#             print(f"your details are : \n")
#             print(f"name : {self.name}")
#             print(f"age : {self.age}")
#             print(f"class : {self.cls}")
#         else:
#             print("sorry no such student exist")


# student1 = register("rohan",18,12)
# student2 = register("vikas",22,12)
# student3 = register("harsh",16,10)

# student3.show_details()



#OOPS pillars 

#inheritance 
#polymorphism
#encapsulation 
#abstraction 



class Animal: #parent class 
    name = "Ape"

    def speak(self):
        print(f"{Animal.name} is speaking ") 

class Human(Animal): #child class
    pass

obj = Animal()
obj2 = Human()
print(obj2.name)
#an object of your child class can access all the attributes and 
#methods of your parent class 
