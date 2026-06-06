name ="Mohit"
# print (name[::-1])
# print (len(name))
# print (name.upper())
# print (name.lower())

#-------------------------------------------------------------------------------------------------------------------
# Arrange string characters such that lowercase letters should come first

name = "PyThon"
lower = " "
upper = " "

for i in name:
    if i.islower():
        lower = lower + i
    else:
        upper = upper + i
print(lower + upper) 

#-------------------------------------------------------------------------------------------------------------------
# Count all letters, digits, and special symbols from a given string

str1 = "P@#yn26at^&i5ve"
chr = 0
digit = 0
symbol = 0
for i in str1:
    if i.isalpha():
        chr +=1
    elif i.isdigit():
        digit+=1
    else:
        symbol+=1

print(f"chr = {chr}")
print(f"digit = {digit}")
print(f"symbol = {symbol}")


#-------------------------------------------------------------------------------------------------------------------
# Count Vowels from given string

name = input(" enter your name = ")    # input string
count = 0    # 
for i in name:    # string ke har character par loop chalana

    if i in "aeiouAEIOU":     # check karna ki character vowel hai ya nahi
        count +=1
print(f"{count} wovels hai")



#-------------------------------------------------------------------------------------------------------------------
# Reverse a string

name = input("enter the name : ")
rev = name [::-1]
print(rev)

#-------------------------------------------------------------------------------------------------------------------
# Check string is Pallindrome or not**

name = input("enter the name : ")
rev = name[::-1]
if name == rev:
    print ( "this string is pallindrome" )
else:
    print ("this string is not pallindrome")
































