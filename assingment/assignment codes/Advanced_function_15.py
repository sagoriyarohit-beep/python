"""
Q1. Write a program using `*args` to find the sum of all numbers.

Input:
10 20 30 40

Output:
Sum = 100
"""

def total(*n):
    sum = 0
    for i in n:
        sum +=i
    return sum
print(total(10,20,30,40))



"""
Q2. Write a program using `*args` to find the largest number.

Input:
15 8 45 22 11

Output:
Largest Number = 45
"""     

def big(*n):
    largest = 0
    for i in n:
        if i > largest:
            largest = i
    return largest
print(big(15,8,45,22,11))



"""
 Q3. Write a program using `*args` to calculate the average of given numbers.

Input:
10 20 30 40

Output:
Average = 25.0
"""

def avetage(*n):
    count = len(n)
    total = 0
    for i in n:
        total += i
    return  total / count
print(avetage(10,20,30,40))



"""
### Q4. Write a program using `**kwargs` to display student information (Name, Age, Course, City).

Output:
Name : Rahul
Age : 21
Course : B.Tech
City : Bhopal
"""

def info(**s):
    for key , value in s.items():
        print(f"{key} : {value}")
info(name = "rohit" , age = "21" , course = "b.tech" , city = "bhopal")



"""
### Q5. Write a program using `**kwargs` to display employee details (Name, Salary, Department, Experience).

Output:
Name : Amit
Salary : 45000
Department : IT
Experience : 3 Years
"""
def details(**n):
    for key , values in n.items():
        print(f"{key}:{values}")
details(Name = "rohit" , Salary =45000 , Department="IT" , Experience = "3 Years")



"""
Q6. Create a lambda function to find the square of a number.

Input:
6

Output:
36
"""
square = lambda n: n**2
print(square(6))



"""
Q7. Create a lambda function to multiply two numbers.

Input:
7 8

Output:
56
"""
multiply = lambda a,b: a*b
print(multiply(7,8))



"""
Q8. Create a lambda function to find the cube of a number.

Input:
4

Output:
64
"""
cube = lambda a: a**3
print(cube(4))



"""
Q9. Create a lambda function to check whether a number is Even or Odd.

Input:
9

Output:
Odd
"""
check = lambda n: "even" if n%2==0 else "odd"
print(check(9))



"""
Q10. Create a lambda function to find the greater number between two numbers.

Input:
25 40

Output:
40
"""
greater = lambda a,b: a if a>b else b
print(greater(25,40))



"""
Q11. Write a program using `*args` to count how many numbers are passed to the function.

Input:
5 10 15 20 25

Output:
Total Numbers = 5
"""
def count(*n):
    total = 0
    for i in n:
        total +=1
    print(total)
count(5,10,15,20,25)



"""
Q12. Create a lambda function to calculate `a^b` (power).

Input:
3 4

Output:
81
"""
power = lambda a,b:a**b
print(power(3,4))


