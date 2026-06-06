#QUESTION 1

# num1 = int(input("enter the 1st number = "))
# num2 = int(input("enter the 2nd number = "))

# if num1 > num2:
#     print(f"{num1} is grater then {num2}")
# elif num1 < num2:
#     print(f"{num1} is smaller then {num2}")
# else:
#     print("both are same")


#QUESTION 2

# gen = input("enter your gender M or F = ")             ########

# if gen == "f" or  gen == "F" or gen == "female":
#     print("good morning mam")
# elif gen == "M" or gen == "m" or gen=="male":
#     print("good morning sir")
# else:
#      print("gender is not define")


#QUESTION 3

# num1 = int(input("enter the number = "))

# if num1 % 2 == 0 :
#     print(f"{num1} is even number")
# else:
#     print(f"{num1} is odd number")


#QUESTION 4

# name = input("enter your name = ")
# age  = int(input("enter your age = "))

# if age >= 18: 
#     print(f"hello {name}, you are a valid vote ")
# else:
#     print(f"hello {name}, you are a unvalid vote ")


#QUESTION 5

# tem = int(input("enter the temperature = "))

# if tem <= 0:
#     print("freezing cold")
# elif tem >= 1 and tem <= 30 :
#     print("pleasent")
# else:
#     print("very hot")


#QUESTION 6

# num1 = int(input("enter the number = "))

# if num1 < -1:
#     print(f"{num1} is negative number")
# else:
#     print(f"{num1} is positive number")


#QUESTION 7

# marks = int(input("enter your marks = "))

# if marks >= 90:
#     print("A+")
# elif marks >= 75:
#     print("A")
# elif marks > 33:
#     print("pass")
# else:
#     print("fail")


#QUESTION 8

# a = int(input("enter the 1st number = "))
# b = int(input("enter the 2nd number = "))

# if a > b:
#     print(a)
# else:
#     print(b)


#QUSTION 9

# tem = int(input("enter the temperature = "))

# if tem >= 40:
#     print("very hot")
# elif tem >= 25:
#     print("warm")
# elif tem >= 1:
#     print("cold")
# else:
#     print("freezing cold")


#QUESTION 10

# salary = int(input("enter your salary = " ))

# if salary >= 50000:
#     print("10% bonus add in your salary")
# else:
#     print("5% Bonus add in your salary")


#QUESTION 11

# pw = input("enter the password = ")

# if pw == "rohit123":
#     print("login successfully")
# else :
#     print("wrong password")


#QUESTION 12

# un = input("enter the user name = ")
# ps = int(input("enter the password = "))

# if un == "rohit" and ps == 1234:
#     print("login successfully")
# elif un == "rohit" and ps != 1234:
#     print("Invaild password")
# elif un != "rohit" and ps == 1234:
#     print("Invaild user name")
# else:
#     print("both are invaild")

#QUESTION 13

# num1 = int(input("please enter the number = "))

# if num1 % 3 == 0 and num1 % 5 == 0:
#     print(f"{num1} is divisible by both 3 and 5")
# elif num1 % 3 == 0:
#     print(f"{num1} is divisible by  3 ")
# elif num1 % 5 == 0:
#     print(f"{num1} is divisible by 5")
# else:
#     print("they connot divisible by both")

# QUESTION 14

    # a = int(input("enter the first number = "))
    # op = input("enetr the operators = ")
    # b = int(input("enter the second number = "))

    # if op == "+":
    #     print(a + b )
    # elif op == "-":
    #     print(a - b )
    # elif op == "*":
    #     print(a * b )
    # elif op == "/":
    #     print(a // b )
    # elif op == "**":
    #     print(a ** b )
    # elif op == "^":
    #     print(a ^ b )

#QUESTION 15

# latter = input("enter the latter = ")

# if latter in "AEIOUaeiou":
#     print(f"{latter} is vowel")
# else:
#     print(f"{latter} is consonent")


#QUESTION 16

#n = int(input("enter the number = "))

# if n%2==0 and n%4==0 and n%6==0 and n%8==0 and n%10==0:
#         print(i)
# elif n%3==0:
#         print(f"is divisible by 3  {n}")
# elif n%5==0:
#         print(f"is divisible by 5  {n}")
# elif n%7==0:
#         print(f"is divisible by 7  {n}")
# elif n%9==0:
#         print(f"is divisible by 9  {n}")
# elif n%11==0:
#         print(f"is divisible by 11  {n}")
# elif n%13==0:
#         print(f"is divisible by 13  {n}")
# elif n%17==0:
#         print(f"is divisible by 17  {n}")
#         print(f"{n} is divisible by {n//17} times")
# elif n%19==0:
#         print(f"is divisible by 19  {n}")




#----------------------------------------------------- for loop -------------------------------------------------------------------------------



#QUESTION 1

# a = int(input("enter the number = "))

# for i in range(1,a+1,1):
#     print("hello world")


#QUESTION 2

# num = int(input("enter the number = "))

# for i in range(1,num+1,1):
#     print(i)
 

#QUESTION 3

# num = int(input("enter the number = "))

# for i in range(1,num+1,-1):
#     print(num )



#QUESTION 4

# a = int(input("enter the number = "))

# for i in range (a):
#     print("hello world")


#QUESTION 5

# n = int(input("tell your number = "))

# for i in range (1,n+1):
#     print(i)


#QUESTION 6

# n = int(input("tell your number = "))

# for i in range (n,0,-1):
#      print(i)


#QUESTION 7

# n = int(input("tell your number = "))

# for i in range (1,11,):
#       print(f"{n} x {i} =  {i*n} ")


#QUESTION 8

# n = int(input("tell your number = "))
# sum = 0
# for i in range (1,n+1,):
#     sum = sum + i
# print(sum)


#QUESTION 9

# n = int(input("enter the number = "))
# sum = 1
# for i in range (1,n+1):
#     sum = sum * i
# print(f"{n}! = {sum}")


#QUESTION 10

# n = int(input("enter the number = "))
# even = 0
# odd = 0
# for i in range (1,n+1):
#     if i%2==0:
#         even = even + i
#     else:
#         odd = odd + i
    
# print(f"even = {even}")
# print(f"odd = {odd}")


#QUESTION 11

# n = int(input("enter the number = "))

# for i in range(1,n+1):
#     sum = i*"*"
#     print(sum)


#QUESTION 12

# n = int(input("enter the number = "))

# for i in range(n,0,-1):
#     sum = i*"*"
#     print(sum)


# #QUESTION 13

# n = int(input("enter the number = "))

# for i in range(1,n+1,1):
#     for j in range(1,i+1,1):
    
#      print(j,end="")
#     print()


# Outer loop rows ke liye hai
# Ye loop 1 se 5 tak chalega


# for i in range(1, 6):

#     # Inner loop numbers print karega
#     # Har row me 1 se i tak numbers print honge
#     for j in range(1, i + 1):

#         # Number print karo
#         # end="" ki wajah se next line me nahi jayega
#         print(j, end="")

#     # Ek row complete hone ke baad
#     # next line me jane ke liye
#     print()



# #QUESTION 14

# n = int(input("enter the number = "))
# for i in range(1,n+1):
#      if i == 3:
#          print(" ")
#          continue
#      print(i*"*")


#QUESTION 15

# n = int(input("enter the number = "))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum) 


#QUESTION 16

# n = int(input("enter the number = "))
# sum =1
# for i in range(1,n+1,):
#     sum *= i
# print(sum)


#QUESTION 17

# n = int(input("enter the number = "))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if i%2==0:
#         even +=i
#     else:
#         odd+=i
# print(f"even number = {even}")
# print(f"odd number = {odd}")


#question 18

# n = int(input("enetr the number = "))

# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")
 

#question 19

# n = int(input("enter the number = "))

# for i in range(1,n+1):
#     if i%3==0 and i%5==0:
#         print(f"{i} is divided by both 3 and 5")
  

#QUESTION 20

# n = int(input("enter the number = "))

# for i in range(1,n):
#     if n%i==0:
#         print(i)


#QUESTION 21

# n = int(input("enter the number = "))
# sum = 0
# for i in range(1,n):
#     if n % i == 0:
#       sum = sum + i
# print(sum)


#QUESTION 22

# Prime numbers ka total sum store karne ke liye variable
# sum = 0

# # 1 se 50 tak numbers check karne ke liye loop
# for num in range(1, 51):

#     # Har number ke factors count karne ke liye
#     count = 0

#     # 1 se lekar current number tak divide check karenge
#     for i in range(1, num + 1):

#         # Agar number completely divide ho raha hai
#         if num % i == 0:

#             # To factor count badha do
#             count += 1

#     # Agar factors sirf 2 hain
#     # (1 aur khud number)
#     # To number prime hai
#     if count == 2:

#         # Prime number print karo
#         print(num)

#         # Prime number ko sum me add karo
#         sum += num

# # Sabhi prime numbers ka final sum print karo
# print("Prime numbers ka sum =", sum)


#-----------------------------------------------------WHILE LOOP-------------------------------------------------------

#QUESTION 1

# n = 0
# while n<11:
#     print(n)
#     n+=1


#QUESTION 2

# n = 10
# while n>=1:
#     print(n)
#     n-=1


#QUESTION 3

# n = 0
# while n<11:
#     if n==5:
#         break
#     print(n)
#     n+=1


#QUESTION 4

# n = 12345
# sum = 0
# while n > 0:
#     last= n % 10
#     n = n//10
#     sum=sum+last
#     print (sum)



#-------------------------------------------------------- string ------------------------------------------------



#QUESTION 1

# a = "PyThon"
# upper = ""
# lower = ""
# for i in a:
#     if i.islower():
#         lower =lower + i
        
#     else:
#         upper = upper + i
# print(lower + upper)



#QUESTION 2

# n = "P@#yn26at^&i5ve"
# char = 0
# digit = 0
# symbol = 0
# for i in n :
#     if i.isdigit():
#         digit += 1
#     elif i.isalpha():
#         char += 1
#     else:
#         symbol +=1

# print(char)
# print(digit)
# print(symbol)


#QUESTION 3

# name = input(" enter your name = ")
# count = 0
# for i in name:
#     if i in "aeiouAEIOU":
#         count +=1
# print(f"{count} wovels hai")

#                                                      combine practice question


# n = int(input("enter the number : "))
# if n < 0 :
#     print("negative")
# elif n==0 :
#     print ("zero")
# else:
#     print("positive")

# n1 = int(input("enter the number : "))
# n2 = int(input("enter the number : "))
# if n1 > n2:
#     print(f"{n1} is greater then n2")
# elif n1<n2:
#     print(f"{n2} is greater then n1")
# elif n1 == n2 :
#     print("both are equal")


# n = int(input("enter the number : "))
# if n % 2 == 0:
#     print("even")
# else:
#     print("odd")

# n = int(input("enter your age : "))
# if n >= 18:
#     print("you can vote")
# else:
#     print("you connot vote")

# n = int(input("enter the number : "))
# for i in range(1,n+1):
#     print(i)

# for i in range(1,51):
#     if i % 2 == 0:
#         print(i)

# n = int(input("enter the number : "))
# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")

# sum =0
# for i in range(0,51,10):
#     sum += i
# print(f"sum = {sum}")

# n = int(input("enter the number : "))
# if n % 3 == 0 and n % 5 == 0:
#     print("divisible by both")
# elif n % 3 == 0:
#     print("divisible by 3")
# elif n % 5 == 0:
#     print("divisible by 5")
# else:
#     print("connot divisible by both")

# n = int(input("enter the number : "))
# for i in range(1,n+1):
#     if i % 2 == 0:
#         print(i)
#     elif i % 3 == 0:
#         print(i)

# n = int(input("enter the number : "))
# sum = 0
# for i in range (1,n+1):
#     if n%i==0:
#         sum += 1
# if sum == 2:
#     print("prime number")
# else:
#     print("not prime number")
        
# n = int(input("enter the number "))
# sum = 0
# while n > 0:
#     last = n % 10
#     n = n // 10
#     sum = sum + last
# print(sum)


#                                                        PRACTICE QUESTION


# n = int(input("enter the number : "))
# for i in range(1,n+1):
#     print("hello world")


# n = int(input("enter the number : "))
# for i in range (1, n):
#     print(i)

# n = int(input("enter the number : "))
# for i in range(n,0,-1):
#     print(i)


# n = int(input("enter the number : "))
# for i in range(1,11):
#     print(f"{n}  x  {i}   =    {n*i}")



# n = int(input("enter the number : "))
# sum = 0
# for i in range(1,n+1):
#     sum += i
# print(sum)

# n = int(input("enter the number : "))
# fact = 1
# for i in range(n,0,-1):
#     fact *= i
# print (fact)


# n = int(input("enetr the number : "))
# even = 0
# odd = 0
# for i in range(1,n+1):
#     if i % 2 == 0:
#         even += i
#     else:
#         odd += i
# print(f"the sum of even no {even}")
# print(f"the sum of odd no {odd}")


# n = int(input("enter the number : "))
# for i in range(1,n+1):
#     if i % 3 == 0 and i % 5 == 0 :
#         print(f"{i} is divided by both")

# n = int(input("enter the number : "))
# for i in range (1,n):
#     if n % i == 0:
#         print(i)

# n = int (input("enter the number : "))
# sum  = 0
# for i in range (1,n):
#     if n % i == 0:
#         sum += i
# print (sum)
        
# n = int (input("enter the number : "))
# sum = 0
# for i in range (1,n):
#     if n % i ==0:
#         sum += i
# if n == sum:
#     print (f"{n} is perfect number")
# else:
#     print(f"{n} not perfect number ")


#Write your Code
n = 12
n1 = 18
sum = 0
for i in range(1, n1+1):
    if n % i == 0 and n1 % i ==0:
        sum = sum + i
        
    print (sum)





