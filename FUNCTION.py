# # function ka naam = variable name

# def greet(): # function defining
#     print("hello world")
# greet() #function call     {zitti bar call karoge ge utti bar print ho ga}


# #-------------------------------------------------------------------------------------------------------------------
# def greet(): 
#     name = input("enter your name : ")
#     print(f"hello {name}!")
# greet() 


# #-------------------------------------------------------------------------------------------------------------------
# def greet( name ): #parameters     
#     print(f"hello {name}!")
# greet("dhoni")  # argument
# greet("virat") 


# #-------------------------------------------------------------------------------------------------------------------
# # print greatest betwen 2 variable

# def greatest():
#     a = 10
#     b = 5 
#     if a > b:
#       print (f"{a} is greater then {b}")

#     elif b>a:
#         print(f"{b} is greater then")

#     else:
#         print("both are equal")

# greatest()
 

##------------------------------------------------------------------------------------------------------------------------
# def add():
#     a = 10
#     b = 20
#     c = a+b
#     return c

# print(add())


##-----------------------------------------------------------------------------------------------------------------------
# def greet():
#     return "hello"
# print(greet())


##----------------------------------------------------------------------------------------------------------------------
# def add ():
#     name = "hello"
#     return name

# def add():
#     print(greet())
#     a = 10
#     b = 20
#     return a + b

 # print(add()) 


##----------------------------------------------------------------------------------------------------------------------
# def add(a , b):   #function define krte waqt parameters.

#     print(a+b)
# add(10,20)  #function call krte waqt arguments.
 

##----------------------------------------------------------------------------------------------------------------------
# def add( a : int, b : int):
#     print(a + b)

# # add(10,20)


# def add( a : bool, b : bool ):
#      print(a + b)

# add(True,True)

# ##----------------------------------------------------------------------------------------------------------------------
# def add( a , b = 0):    #default parameters.
#      print(a+b)
# add (10,20)


# ##----------------------------------------------------------------------------------------------------------------------
# #accept an parameter name as "n" and print factorial of "n" using function

# def factorial (n):
#     sum = 1

#     for i in range(n , 0 , -1):
#           sum *= i      # shorthand operator
#     return(sum)
     
# print(factorial(5))
          

# # 5 . keyword argument
# def info (name , gender , age , address):
#     print(name)
#     print(age)
#     print(gender)
#     print(address)

# info(gender = "m" , age =52 , address= "bhopal" , name = "mukeash")



# check if a number is paillndrom or not using keyword argument

# def info(num):
#     copy = num
#     rev = 0
#     while num > 0:
#         last = num % 10
#         rev = rev * 10 + last
#         num = num // 10

#     if copy == rev:
#         print(f"{copy} is a palindrome number")
#     else:
#         print(f"{copy} is not a palindrome number")

# info(num = 1221)





#------------------------------------------------------recursion---------------------------------------------





# def display (num): #num =1s
#     if num > 10 :
#         return
#     print(num)
#     display(num + 1)  # function calling itself 

# display(1)


## factorial using recursion.


# def factorial(n):
#     if n == 0 or n == 1:  # Base case
#         return 1
#     else:
#      return n * factorial(n - 1)  # Recursive call

# print(factorial(5))
 

#lambda , args , kwarge



#--------------------------------------------------- *args ----------------------------------------------


# *args -> accepts argument in form of tuple.

def add(*chacha):
    sum = 0
    for i in chacha:
        sum +=i
    return sum
print(add(10,20,30))



#------------------------------------------------- **kwargs ---------------------------------------------


# **kwargs -> dictionary data accept and return

def info(**details):
    for key , value in details.items():
        print(key , value)
info(name="chacha" , age = 40 , gender = "M" , address = "bhopal" , wife ="chachi")



#----------------------------------------------- lambda -------------------------------------------------

add = lambda a,b: a+b
print(add(10,20))


power = lambda a,b: a**b
print(power(2,3))




