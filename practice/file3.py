class student:
    def __init__(self):
        self.__marks=0
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        self.__marks=marks
s1=student()
print("before setter",s1.get_marks())
s1.set_marks(89)
print("After",s1.get_marks())      
            