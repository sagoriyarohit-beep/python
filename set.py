# SETS
"""
empty set -> {} , set().
1.  values sets cannot be duplicate.
2.  sets are un ordered or subscriptable.
3.  hetogenous.
4.  mutable.
"""



s = set()
print(type(s))



#-------------------------------------------- methods in sets ---------------------------------------------------

#1.  .add a new value in set.
s = {200, 300, 400, 500}
s.add(100)
print(s)


#2.  .removing an element from the set
s = {200, 300, 400, 500}
s.remove(200)
print(s)

#3.  .discard(6) #agar value exist nahi karti toh it will return you exact set bina kisi error ke

s = {200, 300, 400, 500}
s.discard(100)
print(s)


#4.  .clear() sab hata dega set mai se

s = {200, 300, 400, 500}
s.clear()
print(s)



#------------------------------------------ ADVANCED METHODS ----------------------------------------------------

"""
1. union -> sare element between your sets.
2. intersection -> dono set ke beech mai jo common value.
3. difference -> s1 mai ho but s2 mai na ho
4. symmetric difference -> common element ho chodh ke jo bach rha woh laa do.

"""
#1

s1 = {1,2,3,4,5}
s2 = {1,2,6,7,8}

print(f"union of set1 and set2 is {s1.union(s2)}")

#2

s1 = {1,2,3,4,5}
s2 = {1,2,6,7,8}

print(f"intersection of set1 and set2 is {s1.intersection(s2)}")

#3

s1 = {1,2,3,4,5}
s2 = {1,2,6,7,8}

print(f"difference of set1 and set2 is {s1.difference(s2)}")

#4

s1 = {1,2,3,4,5}
s2 = {1,2,6,7,8}

print(f"symmetric difference of set1 and set2 is {s1.symmetric_difference(s2)}")





#------------------------------------------------------- QUESTIONS--------------------------------------------------

l = [1,2,1,2,1,3,3,3,4,5,6,7]
s = set()
for i in l:
    s.add(i)
print(s)


def minimumoperations(self,nums:list[int]) -> int:
    new = set() # create empty set , jiske andar unique element 
    for i in nums:
        if i == 0 : # agar list mai 0 aata hai toh usse list mai add nhi karenge
            continue
        else:
            new.add(i)

    return len(new)
print(minimumoperations)







