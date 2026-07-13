class student:
    def __init__(self,name,age,course):

        self.name = name
        self.age = age
        self.course = course

    def copy(self):
        print("student details")
        print("my name is",self.name)
        print(f"my age is {self.age}")
        print(f"my course is {self.course}")
rohit = student("rohit",21,"data science")
rohit.copy()
 


