"""
Q1. Sort List in Ascending Order

Input
nums = [45, 12, 78, 23, 5]

Output
[5, 12, 23, 45, 78]
"""
n = [45, 12, 78, 23, 5]
for i in range(len(n)):
    for j in range(i+1,len(n)):
        if n[i] > n[j]:
            n[i],n[j] = n[j],n[i]
print(n)



"""
## Q2. Sort List in Descending Order

Input
nums = [45, 12, 78, 23, 5]

Output
[78, 45, 23, 12, 5]
"""
l = [45, 12, 78, 23, 5]
for i in range (len(l)):
    for j in range (i+1,len(l)):
        if l[i] < l[j]:
            l[i],l[j] = l[j],l[i]
print(l)



"""
## Q3. Find Largest Number

Input
nums = [12, 45, 89, 23, 67]

Output
89
"""
nums = [12, 45, 89, 23, 67]
largest = 0
for i in nums:
    if largest < i:
        largest = i
print(largest)



"""
## Q4. Find Second Largest Number

Input
nums = [12, 45, 89, 23, 67]

Output
67
"""
nums = [12, 45, 89, 23, 67]
largest = 0
s_largest = 0
for i in nums:
    if largest < i:
        s_largest = largest
        largest = i
    elif s_largest < i :
        s_largest = i
print(s_largest)



"""
## Q5. Remove Duplicate Elements

Input
nums = [1, 2, 3, 2, 4, 1, 5]

Output
[1, 2, 3, 4, 5]
"""
n = [1, 2, 3, 2, 4, 1, 5,1]
for i in range(len(n)):
    for j in range(i+1,len(n)-1):
        if n[i] == n[j]:
            n.pop(j)
print(n)

# #         or

n = [1, 2, 3, 2, 4, 1, 5,1]
for i in range(len(n)):
    j = i +1
    while j < len(n):
        if n[i] == n[j]:
            n.pop(j)       #----------------------- 
        j +=1
print(n)



"""
## Q6. Count Frequency of Number 5

Input
nums = [5, 2, 5, 7, 5, 1]

Output
3
"""
nums = [5, 2, 5, 7, 5, 1]
frequency = 0
for i in nums:
    if i == 5:
        frequency += 1
print(frequency)













