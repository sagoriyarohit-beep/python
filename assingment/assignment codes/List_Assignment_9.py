"""
Q1. Print All Elements

Create a list:

nums = [10, 20, 30, 40, 50]

Print each element using a `for` loop.

**Expected Output**

10
20
30
40
50
"""
num = [10, 20, 30, 40, 50]
for i in num:
    print(i)



"""
Q2. Print Index and Value

Create a list:

nums = [5, 10, 15, 20]

Print index and value together.

**Expected Output**

0 5
1 10
2 15
3 20
"""
nums = [5, 10, 15, 20]
for i in range(len(nums)):
    print(i , nums[i])



"""
### Q3. Print Numbers Greater Than 15

nums = [1, 67, 10, 25, 14, 77]

Print only numbers greater than 15.

**Expected Output**

67
25
77
"""
nums = [1, 67, 10, 25, 14, 77]
for i in nums:
    if i > 15:
        print(i)



"""
Q4. Count Even Numbers

nums = [12, 5, 8, 7, 10, 13, 16]

Count how many even numbers are present.

**Expected Output**

Total Even Numbers = 4
"""
nums = [12, 5, 8, 7, 10, 13, 16]
total = 0
for i in nums:
    if i % 2==0:
        total +=1
print(f"total even number = {total}")



"""
Q5. Find Sum of List

nums = [10, 20, 30, 40, 50]

Find the sum using a loop.

**Expected Output**

150
"""
nums = [10, 20, 30, 40, 50]
total = 0
for i in nums:
    total += i
print(total)



"""
Q6. Find Largest Number

nums = [23, 45, 12, 89, 34]

Find the largest number .

**Expected Output**

89
"""
nums = [23, 45, 12, 89, 34]
largest = 0
for i in nums:
    if i>largest:
        largest = i
print(largest)

#      or

l = [23, 45, 12, 89, 34]
largest = l[0]
for i in range(len(l)):
    if l[i] > largest:
        largest = l[i]
print(largest)



"""
Q7. Print Elements at Even Index

colors = ["Red", "Blue", "Green", "Black", "White"]

Print elements whose index is even.

**Expected Output**

Red
Green
White
"""
colors = ["Red", "Blue", "Green", "Black", "White"]
for i in range(len(colors)):
    if i%2==0:
        print(colors[i])



"""
Q8. Create a New List of Squares

nums = [1, 2, 3, 4, 5]

Create a new list containing squares of all numbers.

**Expected Output**

[1, 4, 9, 16, 25]
"""
nums = [1, 2, 3, 4, 5]
news = []
for i in nums:
    news.append(i**2)
print(news)



"""
Q9. Count Positive and Negative Numbers

nums = [10, -5, 20, -8, 15, -2]

Count positive and negative numbers separately.

**Expected Output**

Positive = 3
Negative = 3

"""
nums = [10, -5, 20, -8, 15, -2]
positive = 0
negative = 0
for i in nums:
    if i > 0:
        positive +=1
    else :
        negative +=1
print(positive)
print(negative)



"""
Q10. Second Largest Number

nums = [12, 45, 23, 89, 67]

Find the second largest number.

**Expected Output**
67
"""
nums = [12, 45, 23, 89, 67]
largest = 0
s_largest = 0
for i in nums:
    if largest < i:
        s_largest = largest
        largest = i
    elif s_largest < i:
        s_largest = i
print(s_largest)


#---------------------------------------C0MPLETE-----------------------------------------------