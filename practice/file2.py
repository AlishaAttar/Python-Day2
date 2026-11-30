import datetime
import grade
import time
import threading
class stud():
    def __init__(self):
        self.name="alisha"  #setting the value
        self.rollno=5
        self.admission_date=datetime.date.today()
    def set_marks(self,marks):
        self.__marks=marks
    def get_marks(self):
        return self.__marks
    def calculate_grade(self):
        if self.__marks>=90:
            return "A"
        elif self.__marks>=70:
                return "B"
        elif self.__marks>=50:
                return "C"
        elif self.__marks<40:
                return "F"
                
        
    def validate_marks(self,marks):
        try:
            if marks < 0 or marks > 100:
              raise ValueError("Invalid")
            self.set_marks(marks)
            print("Marks",self.get_marks())
        except ValueError:
         print("something went wrong")
    def show_date(self):
        print("Admission date:",self.admission_date) 
    
          
s1=stud()              
s1.show_date()

print("name:",s1.name) #accessing the var outside the class  
print("roll no:",s1.rollno)  
s1.set_marks(90)
print("the marks are:",s1.get_marks()) 
print(s1.calculate_grade()) 
print(grade.calculate_grade(10))
s1.validate_marks(120)
def gen_report():
             print("report gen started")
             time.sleep(3)
             print("report gen ended")
t1=threading.Thread(target=gen_report)
t1.start()
t1.join()

             
    
    
         
         