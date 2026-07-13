# tuples

"""
(paranthesis) -> empty tuples
1. tuples are ordered.
2. tuples are heterogenous.
3. tuples are immutable.
4. tuples can have duplicate values.
5. as there is indexing so slicing is alowed 
"""

t = (1,2,"hello", True , 3.14)
print(t)


a =( 1, 2, 3, 4, 5, 6, 7, 8)
print(a[1:7])


# t = (1,2,"hello", True , 3.14)
# t[2] = 10
# print(t)


#1.  .count() kisi bhe duplicate value ko count kar ne ke liye
a =( 1, 1, 1, 1, 2, 3, 4, 5, 6, 7, 8)
print(a.count(1))


#2.  .index() # first occurence index
a =( 1, 1, 1, 1, 2, 3, 4, 5, 6, 7, 8)
print(a.index(1))





