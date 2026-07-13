
"""
1 HW). print only common element of given two list
"""

l = [1, 2, 3, 4, 5]
l2 = [1, 3, 4, 5, 6]
new =[]
for i in l:
    for j in l2:
        if i == j:
            new.append(i)
print(new)
    



"""
2 HW). YOU HAVE A LIST [1, 2, 3, 4, 5] AND YOU HAVE A VARIABLE K = 2 AND YOU JUST HAVE TO ROTATE THE LIST BY K ELEMENTS.
"""
l = [1, 2, 3, 4, 5]
k = 3
for i in range(k):
    last =l[-1]
    for j in range(len(l)-1,0,-1):
        l[j] = l[j-1]
    l[0]=last
print(l)




"""
3) frequency count.
"""
l = [2, 2, 2, 1, 1, 3, 3, 6, 6, 7, 6, 3, 4, 1, 2,]
d = {}#1:4, 2:3

for i in l:
    if i not in d: # 1 not in d
        d[i] = 1
    else:
        d[i] += 1

print(d)



"""
4). check the list every element is making an pair or not.
"""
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



"""

"""
def minimumoperations(self,nums:list[int]) -> int:
    new = set() # create empty set , jiske andar unique element 
    for i in nums:
        if i == 0 : # agar list mai 0 aata hai toh usse list mai add nhi karenge
            continue
        else:
            new.add(i)

    return len(new)
print(minimumoperations)




"""
HW). find the highest and second highest marks of student and print highest and second highest student in a list.
"""
marks = {"rohit" : 90, 'arun' : 80 , 'piyush' : 85 , 'mayank' : 95 }
largest = 0
s_largest = 0

for i in marks.values():
    if largest < i:
        s_largest = largest
        largest = i
    elif s_largest < i:
        s_largest = i

l = []

for key , value in marks.items():
    if value == largest:
        l.append(key)
    elif value == s_largest:
        l.append(key)
print(l)




















