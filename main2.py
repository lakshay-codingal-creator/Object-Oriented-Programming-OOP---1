class Student:
    def __init__(self,name,rollnumber,dob):
        self.name = name
        self.rollnumber = rollnumber
        self.dob = dob

    def display(self):
        print("The name of this student is",self.name)
        print("The roll number of this student is",self.rollnumber)
        print("The age of this stuudent is",2025-self.dob)

s1 = Student("Rishabh",23,2017)
s1.display()        
s2 = Student("Lakshay",28,2013)
s2.display()