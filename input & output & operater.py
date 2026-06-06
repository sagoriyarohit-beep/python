#-------------------------------------- OUTPUT ------------------------------------------------------

age = 24
name ="harsh"

#1st way to use variable
print("hello your name is ", name ,"and your age is ",age)

#2nd way to use variable
print(f"hello your name is {name} and your age is {age}")

# -------------------------------------- INPUT ------------------------------------------------------

age = input ("enter your age :- ")
print(f" your age is {age}")


# you have to convert the datatype while taking the inputs

age = int(input ("enter your age :- "))        # input mai is taraha change kar sakte hai datatype ko 
print(f" your age after 6 year will be {age + 6}")

name = input(" tell your name :- ")

print(f"your name is {name} and your age after 6 year will be {age + 6}")



#----------------------------------ARITHMETIC OPERATOR-------------------------------------------------

# arithematic operators (+, - , / , * , // , ** , %)

a = 50

print(20 + 20 + 30) #70
print(a - 10 )  #40

print( 15/5)    #3.0
print( 12 // 5 ) #2 this will convert every value to integer

print (2 *45)   #90
print ( 5**4 )  #625

print (20 % 5)  # 0


# take input of rate , time, principal and calculate the simple interest and compound interest

#SI

r = float(input("please tell your rate :- "))
t = float(input("please tell your time :- "))
p= int(input("please tell your principal :- "))

SI = (r*t*p )/ 100

print(f"your simple interest will be {SI}")

#CI

r = float(input("please tell your rate :- "))
t = float(input("please tell your time :- "))
p= int(input("please tell your principal :- "))

ci = (p * (1 + r/100)**t) - p

print(f"your compound interest will be {ci}")


#----------------------------------------------comparision operators------------------------------------------
#{==, !=, <, >, <=, >=, }

print(12 == 12)     #true
print(20 != 20.1)   #true
print(12 < 90)      #true
print(80 > 40)      #true
print(12 >= 12)     #true

#---------------------------------------------- logical operator-----------------------------------------------
#{and , or , not}

#and
# all the operators must be true if even one of the operator is false i will give false result

print(12==12 and 40 > 30)    # true
print(12==12 and 40 > 30 and 40 != 67 and 40 == 40 and 23 >20)  # true

#or
#if all are false i will provide false but if even one operators is true i will provide true

print(12!=12 or 34 <20 or 12==12)   # true

#not
#i will convert true to false and and false to true 

print ( not 20 == 20)       #false

print (12 == 12 and 30 != 45 or 3 == 3)     #true

print ( (12 == 12 and 34 != 56)  and (not bool (" hello ") or 45 != 30))    #true


# assignment operator

a = 10
a = a+30
a = a+20
print(a)

a += 1  #{a = a+1}
a += 2
a += 3
a += 4
a += 5
print(a) 

a *= 1
a *= 2
a *= 3
a *= 4
a *= 5
print(a)
