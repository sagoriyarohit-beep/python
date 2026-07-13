""" data structures()
1 . list
2 . tuples
3 . set
4 . disnary
"""

#1. list

"""
denoted by -> [] squre brackets
1. heterogenous data structures  { multiples type ke data ko store krwa skte hai. }
2. duplicacy is allowed.
3. list is ordered.
4. mutables -> we can change the value of the item in the list
"""

#1 = [] empty list


# l = [10 , 20 , 30 ,40 ,50]
# print(l)
# print(type(l))


# l = [10 , 20 , 30 ,40 ,50]
# print(l[3])


# l = [10 , 20 , 30 ,40 ,50]
# l[3] = 400 # item assignment
# print(l)


# l = [10 , 20 , 30 ,40 ,50]
# l[3] = 400 # item assignment

# # l[5] = 100 index out of range

# print(l)

# # item wise loop.

# l = [10 , 20 , 30 ,40 ,50]

# for i in l :
#     print(i)

# # index wise loop
# l = [10 , 20 , 30 ,40 ,50]
# for i in range(len(l)): # i -> 0,1,2,3,4
#     print(i , l[i])
#     #i -> index of list
#     #l -> item at index



# l= [1,67,10,25,14,77]
# for i in l:
#     if i > 15:
#         print(i)


# l= [1,67,10,25,14,77]
# for i in range(len(l)):
#     if l[i] > 15:
#         print(i)

#sum all the element of the list

# l = [10,20,30,40,50]
# sum = 0
# for i in l:
#     sum = sum +i
# print(sum)



#slicing
# [start = 0: stop -1 : step]
# l = [10, 20 , 30, 40, 50]



#-----------------------------------------------------methods in list---------------------------------------------------


# #1.  .append() -> adding element at th last of list
""" append(100) mai jo bhi item dete hai wo item list ke last main ja kar add ho jata hai """

# l = [10, 20, 30, 40, 50]
# l.append(100)
# print(l) 
"""[10, 20, 30, 40, 50, 100]"""


# #2.  .extend()
""" is se ek list dusri list mai extend ho jati hai """

# l1 = [10, 20, 30, 40, 50]
# l2 = [60, 70, 80]
# l1.extend(l2)
# print(l1)
"""[10, 20, 30, 40, 50, 60, 70, 80]"""


# #3.  .insert(index , value)
"""is mai pehle ek index de kar , laga kar ek value dete hai or wo value list main us index par jakar add ho jati hai"""

# l1 = [10, 20, 30, 40, 50]
# l1.insert(1,100)
# print(l1)
"""[10, 100, 20, 30, 40, 50]"""


# #4.  .pop()
"""is method main jo bhi index denge toh us index ki valu ko remove kar dega"""

# l1 = [10, 20, 30, 40, 50]
# l1.pop(1)
# print(l1)
""" [10, 30, 40, 50] """


# #5.  remove(element)
""" remove(5) mai jo bhi element dete hai wo element list se remove ho jata hai"""

# l1 = [1, 5, 5, 5, 2, 3, 4, 5]
# l1.remove(5)    #agar duplicate value hai toh first occurence remove.
# print(l1)
"""[1, 5, 5, 2, 3, 4, 5]"""


# #6.  len()
"""is se list ki lenght print kar saakte hai"""

# l1 = [1 , 5, 5, 5, 2, 3, 4, 5]
# print(len(l1))

# #7. enumerate()

#------------------------------------------------------question----------------------------------------------------------
"""
38).  Accept List elements and reprint it
"""
# part1 accept element

# n = int(input("enter the size of the list: ")) #5 

# l = []
# for i in range(n): #0,1,2,3,4
#     element = input("enter element for your list: ")
#     l.append(element)
# print(l)




# n = int(input("enter the size of the list: ")) #5 

# l = []
# for i in range(n): #0,1,2,3,4
#     element = input(f"enter element {i} for your list: ")
#     l.append(element)
# print(l)


"""
39). reverse a list without using sclicing
"""
# n = [10, 20, 30, 40, 50]
# new = []
# for i in range(-1,-6,-1):   #or    for i in range(len(l)-1,-1,-1):
#     new.append(n[i])
# print(new)


"""
40) Print positive and negative elements of an List
"""
# l = [10, -9, 20, 30, -12, -15]
# neg = []
# pos = []
# for i in l:
#     if i < 0:
#         neg.append(i)
#     else:
#         pos.append(i)
# print(f"negative {neg}")
# print(f"positive {pos}")


"""
41) Print list in ascending or descending order
"""
#bubble short

# l = [1, 5, 3, 7, 4, 10]
# for i in range(len(l)):
#     for j in range(i+1, len(l)):
#         if l[i]>l[j]:
#             l[i],l[j] = l[j] , l[i]
# print(l)


"""
42) Accept size n from user and create a n size List then take n inputs into the and finally 
   Print the sum of all elements in the List in the following manner
   10 + 20 + 30 = 60
"""
# n = int(input("enter the size of list = "))
# sum = 0
# l = []
# for i in range(n):
#     element = int(input(f"enter the number of list for {i} index "))
#     l.append(element)
# for i in l:
#     sum += i
# print(f"sum = {sum}")


"""
43) Mean of List elements.
"""
# l = [10, 20, 40, 30, 60, 50]
# sum = 0
# for i in l:
#     sum += i
# print(f"mean = {sum // len(l)}")


"""
44) Find the greatest element and print its index too.
   {2, 96, 69, 77, 145, 20} = Max element = 145 found at 4 index
"""
# l = [2, 96, 69, 77, 145, 20]
# max = l[0]  #2
# index = 0 #4
# for i in range(len (l)):
#     if l[i] > max:
#         max = l[i]
#         index = i
# print(f"max element from the list is {max} and at index {index}")


"""
45) Find the smallest element and print its index too.
   {2, 96, 69, 77, 145, 20} = Min element = 2 found at 0 index
 """
# l = [2, 96, 69, 77, 145, 20]
# smallest = l[0] # 2
# index = 0
# for i in range(len(l)):
#     if l[i] < smallest:
#         smallest = l[i]
#         index = i
# print(f"smallest element from the list is {smallest} and at index {index}")


"""
46)  Find the second greatest element0 
     {2, 96, 69, 77, 145, 20} = Second greatest element = 96"""

# l = [2, 96, 69, 77, 145, 20]
# largest = l[0]
# s_largest = l[0]
 
# for i in l:
#     if i > largest:
#         s_largest = largest
#         largest = i

#     elif i > s_largest:
#         s_largest = i

# print(f"second largest element = {s_largest}")


"""
47)  Check if List is sorted or not.
"""
# l = [10, 20, 30, 40]
# c = l[0]
# for i in range(1,len(l)):
   
#         if c < l[i]: # 10 < 20  20 < 30  30 < 40
#             c = l[i]
#         print(c , l[i])


"""
48). check if list is paillendrome or not
"""
# l = [1, 2, 2, 1]
# for i in range(len(l)):
#    if l[i] != l[len(l)-1-i]:
#        print("list is not paillindrome")
#        break
# else:
#     print("paillindrome")


#method --> 2

# l = [1, 2, 2, 1]
# rev_l = []

# for i in range(len(l)-1,-1,-1):
#     rev_l.append(l[i])

# if l == rev_l:
#     print("list is paillindrome")
# else:
#     print('not paillindrome')
   

"""
HW). print only common element of given two list
"""

# l = [1, 2, 3, 4, 5]
# l2 = [1, 3, 4, 5, 6]
# new =[]
# for i in l:
#     for j in l2:
#         if i == j:
#             new.append(i)
# print(new)
    

# """
# HW). YOU HAVE A LIST [1, 2, 3, 4, 5] AND YOU HAVE A VARIABLE K = 2 AND YOU JUST HAVE TO ROTATE THE LIST BY K ELEMENTS.
# """
# l = [1, 2, 3, 4, 5]
# k = 3
# for i in range(k):
#     last =l[-1]
#     for j in range(len(l)-1,0,-1):
#         l[j] = l[j-1]
#     l[0]=last
# print(l)


#Enumerate -> index ke sath unki value bhi dega

# l = [10 , 20, 30, 40, 50]  
# for index, value in enumerate(l):
#     print(index,value)

# for index, value in enumerate(l):
#     print(index+1,value)



"""------------------------------------------------DICTIONARY----------------------------------------------------------"""

#[] -> square bracket  list
#{} -> curly bracket
"""
# key - value pair
# keys cannot be duplicate
but value can be duplicate
1. hetrogenous
2. mutable
3. ordered
"""

# d = {'a':10 , 'b':20, 'c':30, 'd':40}
# #print 40 
# print(d['b'])

# #creating a new key and assigning value to it.
# #aagar disnary mai e pehle se exciset 
# d['e'] = 100
# print(d)

# d = {'a':10 , 'b':20, 'c':30, 'd':40}
# d['e'] = 200 #old value at key "e" will be overwrite.
# print(d)


# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}

# #1. age -> 25

# info['age'] = 25 # item assignment
# print(info)


# #--------------------------------------------------------method dictionary------------------------------------

# #1.  .values() -> sirf dictionary ki values milengi.
# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}
# print(info.values())


# #2.  .keys() -> sirf dictionary ki keys milengi.
# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}
# print(info.keys())


# #3.  .items() -> ye method key or value dono ko print karta hai
# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}
# print(info.items())


# #4.  .pop() -> it accepts key and will remove key and value
# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}
# info.pop('name')
# print(info)


# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}
# print(len(info))


# #traversing

# info = {'name':'rahul', 'age':21, 'marks':50.25, 'presnt':True}
# for i in info: #i -> keys
#     print(i, info[i]) # info[i] -> values.

# #you will only get values from dictionary
# #sirf value chahiye toh
# for i in info.values():
#     print(i)


#5.  .get() -> gives you values of a key and if not present give you none

# d = {'a':10, 'b':20, 'c':30}
# print(d.get('d')) 


# #6.  .update({key:value})
# d = {'a':100, 'b':200, 'c':300}
# print.update({'c':500})
# print(d)


# #7.  .clear() -> remove all the elements.
# d = {'a':100, 'b':200, 'c':300}
# d.clear()
# print(d)

# del d  # del ek keyword hota hai ye memory me se kisi bhi chiz ko dele
# print(d)


#------------------------------------------------------question----------------------------------------------------------

# we have two list and we have to

# l1 = ['a', 'b', 'c', 'd']
# l2 = [10, 20, 30, 40]

# d = {}
# for i in range(len(l1)): #i 0123
#     d[l1[i]] = l2[i]
# print(d)


#  you have a list make the index as the keys and element present on those index as values

# l =[10, 20, 30, 40, 50]

# d = {}
# for i in range(len(l)):
#     d[i] = l[i]
# print(d)

 
# # merge 2 dictionaries.

# d1 = {'a':10 , 'b':20}
# d2 = {'c':30 , 'd':40}

# for i in d2:
#     if i in d2 : 
#         d1[i] = d2[i]
# print(d1)
        
# #---------- or -------      
# #d1.update(d2)
 

# # #4 frequency count.
# l = [2, 2, 2, 1, 1, 3, 3, 6, 6, 7, 6, 3, 4, 1, 2,]
# d = {}#1:4, 2:3

# for i in l:
#     if i not in d: # 1 not in d
#         d[i] = 1
#     else:
#         d[i] += 1

# print(d)

# 5). check the list every element is making an pair or not.

num = [3, 2, 3, 2, 2, 2]
d ={}

for i in num:
    if i not in d:
        d[i] = 1
    else:
        d[i] +=1

 # itni loop jisse i ke andar sirf values aaye

for i in d.values():
    if i % 2 != 0:
        print("not making pairs.")
        break
else:
        print("making pairs.")


