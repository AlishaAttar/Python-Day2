class stud():
    def __init__(self):
        self.name="alisha"  #setting the value
        self.rollno=5
    def set_marks(self,marks):
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def calculate_grade(self):
        if self.__marks>=90:
            return "A"
        if self.__marks>=70:
                return "B"
        if self.__marks>=50:
                return "C"
        if self.__marks<40:
                return "F"
        

s1=stud()
print("name:",s1.name) #accessing the var outside the class  
print("roll no:",s1.rollno)  
s1.set_marks(90)
print("the marks are:",s1.get_marks()) 
print(s1.calculate_grade())   