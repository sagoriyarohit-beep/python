# # 38).  Accept List elements and reprint it

# n = int(input("enter the lenght of list = "))
# l = []
# for i in range(n):
#     element = input(f"enter the {i} index of element = ")
#     l.append(element)
# print(l)


"""
39). reverse a list without using sclicing
"""
n = [10, 20, 30, 40, 50]
new = []
for i in range(len(n)-1 ,-1,-1 ):
    new.append(n[i])
print(new)


"""
40) Print positive and negative elements of an List
"""
l = [10, -9, 20, 30, -12, -15]
neg = []
pos = []
for i in l :
    if i < 0:
        neg.append(i)
    else:
        pos.append(i)
print(f"positive {pos}")
print(f"negative {neg}")


"""
41) Print list in ascending or descending order
"""
l = [1, 5, 3, 7, 4, 10]
ass = []
des = []
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i] > l[j]:
            l[i],l[j]=l[j],l[i]
            
print(l)

"""
 HW). YOU HAVE A LIST [1, 2, 3, 4, 5] AND YOU HAVE A VARIABLE K = 2 AND YOU JUST HAVE TO ROTATE THE LIST BY K ELEMENTS.
"""
l = [1, 2, 3, 4, 5]
k = 3
for i in range(k):
    last = l[-1]
    for j in range(len(l)-1,0,-1):
        l[j] = l[j-1]
    l[0] = last
print(l)






                                    
            


