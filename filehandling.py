"""
mode

operations with a file:
 1.  r -> kisi bhi file ko sirf read kar skte hai.
 2.  a -> kisi bhi existing content le last mai new content add kr denge.
 3.  w -> 1. agar file exist nhi krti hai toh create kar dega
          2. content daal dega but agar already content exists krta hai file mai toh new se replace.
 4.  x -> create file.
 """


#reading a file.

file = open("pt.py","r")
print(file.read())
file.close()


# # using "w" mode 

# file = open('superman.text','w')
# file.write('this is batman file')
# file.close()


# #using "a"mode

# file = open("superman.text",'a')
# file.write("this content is added at last.")
# file.close()



# with open("superman.text","r") as chacha:
#     print(chacha.read())

# with open('batman.text','w') as file:
#     file.write("this is batman file")




# import os  #operating system
# os.remove("batman.text")