a = ord("A") 
b = chr(65)

print(a)    # 65  (unicode of A) 
print(b)    # "A" (character from unicode)


#-----------------------------------------------STRING INDEXING---------------------------------------------------

a = "hello"

# h   e   l   l   o
# 0   1   2   3   4  positive
# -5 -4  -3  -2  -1  negative

print(0)    # h
print(-1)   # o

b = "harsh"

print(a[0]) # h
print(a[1]) # a
print(a[2]) # r
print(a[3]) # s


#-----------------------------------------------STRING SLICING----------------------------------------------------

a = "hello"

# string[start : stop : step]
# [stop] ke liye ek valu jada lete hai

print(a[1:4])     # ell   (index 1,2,3 ----- 4 excluded)
print(a[: :-1])   # olleh (reversed!)

# [ : : 1] agar start indexing valu khali hai toh waha 0 mani jayegi
#          agar stop indexing valu khali hai toh waha last index se +1 jada mani jayegi


b = "harsh"

print(a[1],a[-4])   # a , a

b ="sheriyans"

print(a[0:9:2])    # seias  [ step 2 hai toh ek chod kar valu print hoyegi]
print(a[::])       # sheriyans [agar indexing mai kuch nhi lekha toh puri string print ho jayegi]
print(a[5::1])     # yans


#---------------------------------------------TYPE CONVERSION-------------------------------------------------


a = 12
print(a/2)     # 6.0  [ or is ka data type "int" se change ho kar float ho gaya hai ]

a = 12
a = str(a)     # "str()" is function ka use kisi bhi data type ko string mai change kar ne ke liye kiya jata hai 
print (a)      # "12" [ or is ka data type "int" se change ho kar float ho gaya hai ]

b = 23.56
c = int(a)      #23  {"int()" function ka use kisi bhi data type ko "intiger" mai change kar ne ke liye kiya jata hai}
#               bas ye "string" ki value ko change nhi kar sakta hai
print(b) 

# boolen mai ye 7 value false hoti hai [ 0 , 0.0 , false , "" , [] , {} , () ]
   
print(bool(12))
print(bool("hello"))
print(bool(0))      # false 
print(bool(0.0))    # false
print(bool(""))     # false
print(bool("0"))    # true
print(bool(12.56))



