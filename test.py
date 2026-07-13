#Write a Python function to find the factorial of a given number using recursion

# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * fact(n-1)
# print(fact(5))

#Write a Python function that accepts a number and checks whether it is an Armstrong Number or not

# def armstrong(n):
#     d = n
#     digits = len(str(n))
#     total = 0
#     while n > 0:
#         last = n % 10
#         total = total + last ** digits
#         n = n // 10
#     if d == total:
#         print(f"{d} is an armstrong number")

#     else:
#         print(f"{d} not armstrong number")
# armstrong(153)


#Write a function that accepts a number and returns the sum of its digits

# def total(n):
#     total = 0
#     while n > 0:
#         last = n % 10
#         total = last + total
#         n = n// 10
#     print(total)
# total(12345)


#Write a function that accepts a string and returns the total number of vowels present in it.

# def vowels(n:str):
#     total = 0
#     for i in n:
#         if i in "aeiouAEIOU":
#             total +=1
#     print(total)
# vowels("programming")

"""
Write a Python program that accepts two numbers and prints all the prime numbers between them.
Sample Input
Enter starting number: 10
Enter ending number: 30
Sample Output
11, 13, 17, 19, 23, 2
"""
 
n1 = int(input("enter the starting number = "))
n2 = int(input("enter the ending number =  "))
count = 0

for i in range (n1,n2+1):
    count = 0
    for j in range (1, i+1):
        if i % j == 0:
            count += 1
    if count == 2:
        print(i)



        





