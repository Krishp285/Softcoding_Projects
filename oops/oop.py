import pandas as pd
class Registration_Form:
    def __init__(self,name,email,interested_in,sem,mobile):
        self.name = name
        self.email = email
        self.interested_in = interested_in
        self.sem = sem
        self.mobile = mobile
    def get_info(self):
        print(f"Name: {self.name}, Email: {self.email}, Interested in: {self.interested_in}, Semester: {self.sem}, Mobile: {self.mobile}")
    @staticmethod
    def company_name():
        print("Company Name: XYZ Pvt Ltd")

    

class Batches:
    def __init__(self,name,size):
        self.name = name
        self.size = size
    @staticmethod
    def get_info():
        print("Batches")
    

class Lecture(Batches):
    def __init__(self,name,size,timming,fees):
        super().__init__(name,size)
        self.name = name
        self.size = size
        self.timming = timming
        self.__fees = fees 
    def get_info(self):
        print("Lecture")
    def show_fees(self):
        print(self.__fees)

s1 = Registration_Form("krish", "krishkpatelk2005@gmail.com", "python", 7, "9876543210")
s1.get_info()
s1.company_name()

b1 = Batches("Batch 1", 30)
b1.get_info()

l1 = Lecture("Batch 1", 20, "Python Basics", 5000)

l1.fees = 4000
l1.mobile = "9876543210"
l1.get_info()
print(l1.name , l1.size , l1.timming,l1.fees)
l1.show_fees()