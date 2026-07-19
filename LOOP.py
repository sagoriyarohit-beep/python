#this is for loop
# a = range (50,121,1)

# for i in a:
#     print(i)

# a = range (-10,31,1)

# for i in a:
#     print(i)    # -10 se lekar 30 tak number print ho jayenge

# a = range (10,-21,-1)

# for i in a:
#     print(i)  # 10 se lekar -20 tak number print ho jayenge

# #or


# for i in range (50,121,1):
#     print(i)


# for i in range (-10,31,1):
#     print(i)


# for i in  range (10,-20,-1):
#     print(i)


# for i in  range (100,-1,-1):
#     print(i)

# for i in  range (5,51,5):
#     print(i)                  # is main 5 ka table print ho jayega

# for i in  range (7,71,7):
#     print(i)

# a = int(input(" which number table you wont "))    

# for i in  range (a,a*10+1,a):
#     print(i)                  # # is main 5 ka table print ho jayega


# ------------------------------------------------------ break------------------------------------------------------

# for i in range(1,11):
#     if i == 3:
#         break
#     print(i * 10)

# # ------------------------------------------------------ continue ------------------------------------------------------

# for i in range(1,11):
#     if i == 3:
#         continue
#     print(i * 10)


# for i in range(1,11):
#     if i == 3 or i == 5:
#         continue
#     print(i * 10)

# #------------------------------------------------------ else-----------------------------------------------------------

# for i in range(1,11):
#     if i == 20:
#         break
#     print(i * 10)

# else:
#     print("i will run")




# for i in range(1,11):
#     if i == 20:
#         break
#     print(i * 10)

# else:
#     print("i will run")


#--------------------------------------------------------------------------------------------------------------------------
#Accept an integer and Print hello world n times

a = int(input("enter the number = "))

for i in range(a):
     print("hello world")


#-------------------------------------------------------------------------------------------------------------------------
#Print natural number up to n.

a = int(input("enter the number = "))

for i in range(1,a+1,1):
     print(i)


# print reverse natural n to 1.


# a = int(input("enter the number = "))

# for i in range(a,1-1,-1):
#      print(i)



# Take a number as input and print its table

# n = int(input("enter the number = "))

# for i in range(1,11):
#      print(f"{n} x {i} = {n*i} ")


# Sum up to n terms.

# n = int(input("enter the number = "))
# sum = 0
# for i in range(1,n+1):
#     sum = sum+i
# print(f"sum={sum}")


# Factorial of a number

# n = int(input("enter the number = "))
# fact = 1
# for i in range(1,n+1):
#     fact = fact*i
# print(fact)


# Print the count of all even & odd numbers in a range seperately.

# num = int(input("enter the number = "))

# even = 0 
# odd = 0
# for i in range(1,num+1):
#     if i%2==0:
#         even += 1   #even = even+1
            
#     else:
#         odd += 1    #odd = odd+1
# print(f"even number = {even}")
# print(f"odd number = {odd}")




# s = "hello sherry"
# count = 0
# for i in s: 
#     if i in "aeiouAEIOU":
#         count = count + 1
# print(f"count of vowels are: {count}")



# Print all the numbers which are either divisible by 3 or 5 in a range 

# for i in range (1,21):
#     if i % 3==0 and i % 5==0:
        
#         print(i)


# Print all the factors of a number.


# n = int(input("enter the number = "))
# count = 0               #globle variable {jo kis function ke andar nhi ata hai usse }
# for i in range(1,n+1):
#     if n % i == 0:
#         count +=1
# print(count)


# Check if the number is Prime or not.

# n = int(input("enter the number = "))
# count = 0               
# for i in range(1,n+1):
#     if n % i == 0:
#         count +=1

# if count == 2:
#     print(f"{n} is a prime number")
# else:
#     print(f"{n} is not a prime number")
 

# Print the sum of all factors of a number, 50 - 1 + 2 + 5 + 10 + 25 = 43


# n = int(input("enter the number = "))
# sum = 0               
# for i in range(1,n+1):
#     if n % i == 0:
#         sum = sum + i
# print(sum)



# num = 1025
# n =str(num)
# for i in n:
#     print(i)




#----------------------------------------- While loop-------------------------------------------------

# while loop -> while python mai ek key word hota hai {is ka matlab python main while ka kuch specific work hai }
# we have to make while condition false at same point otherwise it will become infinite loop
# i = 0
# while i < 11:   #jab tak condition ture hai jab tak loop chalega, jese hi condition false ho jayegi to loop bhi stope ho jayega
#     print(i)
#     i = i+1




# i = 0
# while i < 11:       
#     if i == 5:    
#         break
#     print(i)
#     i = i+1


# Accept a number and print its reverse

num = 1054

while num > 0:
    print(num % 10) # last digit ko print kar dega.
    num = num // 10 #last digit ko remove kar dega.
print("num is ",num)






# num = 1054
# sum = 0
# while num > 0:
#     last = num % 10 
#     num = num // 10 
#     sum = sum + last
# print("num is ",sum)

  



# check a no is paillndrome or not

# n = 1221
# copy = n
# reverse = 0

# while n > 0:
#     last = n % 10
#     reverse = reverse * 10 + last
#     n = n // 10

# if copy == reverse:
#     print(f"{copy} is a palindrome number")

# else:
#     print(f"{copy} is not a palindrome number") 





    
# fibonacci number 





































