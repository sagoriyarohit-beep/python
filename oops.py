# """
# when you run your code you always initialize your
# class """
# class factory:
#     print("how are you")

# factory() # this will not run your code inside class

"""--------------------------------------------------------------------------------------------------"""

# class animal:
#     #attributes
#     a = 12 # a variable defined inside a class ia attribute

#     #method
#     def speak(): #a function defined inside a class is a method
#         print("hello i am giraffe") 

# print(animal().a)# calling an attribute

# animal.speak() # calling a method


"""--------------------------------------------------------------------------------------------------"""

"""creating an object"""

# class animal:
#     name = "bear"

#     def speak(a):
#         print("bear is roaring")

""" this is how you create an object"""
# obj = animal()
# obj2 = animal()

# #object has all the power of its class

# print(obj.name) # object can also access attribute and method

# obj.speak() # here we will send one argument by default
# print(obj2.name)


#----------------------------------------------------------------------------------------------------------

# class Bag_factory:
#     def __init__(self): #self will capture the location of object or your class itself
#         print("how are you")


# obj = Bag_factory()

# Bag_factory()
# Bag_factory()
# Bag_factory()




""" ---------------------------------constructor function--------------------------------------------"""


# #whenever you call a class this function will run

# class Bag_factory:
#     def __init__(self): #self will capture the location of object or your class itself

#         print(self)
#         print("how are you")


# obj = Bag_factory()
# Bag_factory()



# class bag_factory:
#     def __init__(self,material,zips,pockets):
#         self.material = material
#         self.zips = zips
#         self.pockets = pockets


#     def showdetails(self):
            
#             print("your bag details are ")
#             print("material is ",self.material)
#             print("total zips are ",self.zips)
#             print("total pockets are ",self.pockets)

# campus = bag_factory("leather",2,4)
# hrx = bag_factory("parachute",3,3)

# campus.showdetails()



# # type of Attribute and methods


# class Regestration:
#     school_name = "sheryians" # class attribute

#     def __init__(self, name,age,email,number):
#         self.name = name # object attribute / instance attribute
#         self.age = age
#         self.email = email
#         self.number = number
        
#     # object method / instance method

#     def details(self): #self will have object location
#         print("i will not tell you any detail")

#     @classmethod
#     def register(cls): #cls will take class location
#         print("you have accessed the class location ")

#     #static method
#     @staticmethod
#     def hello():
#         print("no location is sent")




























#encapsulation


#access modifiers
#public attributes and methods
#protected
#private  ==  using __ in front of any attribute and methods
            #make them private now no one can access them 
            #outside our class


# class animal:
#     name = "lion"
#     __code = "12124dsfgfgg123"

#     def speak(self):
#         print(f"{animal.anme} roars")

#     @classmethod
#     def __imei(cls):
#         return cls.__code
    
# obj = animal()

# print(obj.__imei())




#polymorphism

#method overloading   = whenever you have 2 same name methods inside a single class and both have different 
                        #functionalities this is known as method overloading

#method overriding  = when we have same name methods inside a parent class and a child class,  resulting your
#                      child class object connot access the method of parent class this concept is of method overriding 


 
#abstractmethod

from abc import ABC , abstractmethod

class rules(ABC):
    @abstractmethod
    def perimeter(self):
        pass
    @abstractmethod
    def area(self):
        pass

class square(rules):
    def __init__(self,side):
        self.side = side

    def area(self):
        print(f"area is {self.side * self.side}")

    def perimeter(self):
        print(f"perimeter is {self.side* 4}")

obj = square(5)

obj.perimeter()


#dunder method

class human:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):
        return (f"hello you are {self.name} and your age is {self.age}")
    
    def __add__(self, other):
        return self.age + other.age
    

obj = human("harsh",23)
obj = human("sarthak",23)

print(obj + obj)# this will trigger __add__ method


print(obj)# this will trigger __str__ method
        
        
 
 






















