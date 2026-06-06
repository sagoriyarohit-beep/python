# if false:
#     print(" hello my if statement")
# else:
#     print(" hello my else statement")

if True:
    print(" hello my if statement")
else:
    print(" hello my else statement")
#---------------------------------------------------------------------------------------------    

age = int(input("enter you age = "))

if age >= 18:
    print("you can vote")
else :
    print("you cannot vote")

#-----------------------------------------------------------------------------------------------

money = int(input("mummy paise do :- "))

if money == 10:
    print("mai jaa raha chips khane")

elif money == 50:
    print("mai jaa raha kinder joy")

elif money == 100:
    print("mai jaa raha pizza khane")

else:
    print("mai jaa raha kapde kharidne")

#------------------------------------------------------------------------------------------------

a = int(input(" please tell your 1st numder = "))
b = int(input(" please tell you 2nd  numder = "))

if (a>b):
    print(f" {a} is grater then {b}")
elif a < b :
    print(f" {a} is smaller then {b}")
else:
    print(f" {a} is equal then {b}")

#-------------------------------------------------------------------------------------------------

gen = input("tell your gander (m,f) = ")

if gen == "m" or "M":
    print("good morning sir")

elif gen == "f" or "F":
    print("good morning mam")

else:
    print("gender not defined")

#----------------------------------------------------------------------------------------------

num = int(input("enter your number = "))

if num % 2 == 0:
    print("a is even number")

else:
    print("a is odd number")

#-----------------------------------------------------------------------------------------------

name = input("enter your name = ")
age = int(input("enter your age = "))

if age >= 18:
    print(f"hello {name} you are vail voter")
else:
    print(f"hello {name} your are not a valid voter you can after{18 - age} years ")

#------------------------------------------------------------------------------------------------

year = int(input ("tell your year = "))

if year % 100 == 0 and year % 400 == 0:
    print("leap year")
elif year % 100 != 0 and year % 4 == 0:
    print("leap year")
else:
    print("not a leap year")

#-------------------------------------------------------------------------------------------------

tem = float(input("tell your temperature = "))

if tem >= -5 and tem <= -10:
    print ("freezing cold")
elif tem >= 11 and tem <= 25:
    print("plesent temperature")
elif tem >= 26 and tem <= 40:
    print("hot temperature")
elif tem >= 41 and tem <= 60:
    print(" very hot temperature")
else:
    print("not in range")

#-------------------------------------------------------------------------------------------------

a = int(input("enter your number = "))
b = int(input("enter your number = "))
c = int(input("enter your number = "))
    
if a == b and b ==c : # a==b==c
    print("all are equal")
elif a == b or b == c or c == a:
    print("any two are equal")
else:
    print("none of then are equal")

#-------------------------------------------------------------------------------------------------

char = input("give me an alphabet")

if char in "AEIOUaeiou":      # char == 'a' or char== "e" or char=="i" or char=="o" or char=="u":
    print("vowel")
else:
    print("consonent")
