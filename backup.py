# class student:
#     def __init__(self,name,age,course):

#         self.name = name
#         self.age = age
#         self.course = course

#     def copy(self):
#         print("student details")
#         print("my name is",self.name)
#         print(f"my age is {self.age}")
#         print(f"my course is {self.course}")
# rohit = student("rohit",21,"data science")
# rohit.copy()
 

# def aaaa(text):
#     d = {}
#     for i in text :
#         if i  in d :
#             d[i] = 1
#         else:
#             d[i] += 1
#         return d 
# text = input("enter the string :")
# print(aaaa(text))



# def word_count(sentence):
#     words = sentence.split
#     word_count = {}
#     for word in words:
#         if word in word_count:
#             word_count[word] += 1
#         else:
#             word_count[word ] = 1
#         return word_count
# sentence = input("enter the sentence")



# def long_word(sentence):
#     words = sentence.split()
#     long_word = ""
#     for i in words:
#         if len(i) > len(long_word):
#             long_word = i
#     return long_word
# sentence = input("enter a sentence :")
# print(long_word(sentence))



# def find_dupli(numbers):
#     duplicate = []
#     for i in numbers:
#         if numbers.count(i) > 1 and i not in duplicate:
#             duplicate.append(i)

#     return duplicate
# numbers = [1,2,3,4,3,2,4,5,4,4,3,3]
# result = find_dupli(numbers)
# print(result)



# def find_dupli(numbers):
#     duplicate = []
#     for i in numbers:
#         if numbers.count(i) < 2 and i not in duplicate:
#             duplicate.append(i)

#     return duplicate
# numbers = [1,2,3,4,3,2,4,5,4,4,3,3]
# result = find_dupli(numbers)
# print(result)



def arm_range(start, end):
    for num in range(start,end+1):
        temp = num
        digit = len(str(num))
        total = 0
        while temp > 0:
            digit = temp % 10
            total += digit ** 3
            temp //= 10
        if num == total:
            print(f"armstong_number{num}")
arm_range(100,1000) 



