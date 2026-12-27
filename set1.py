import datetime
import time
import threading 
class Room:
    def __init__(self,roomno,roomtype,charge):
        self.roomno=roomno
        self.roomtype=roomtype
        self.__charge=charge

    def display(self):
        print("The room no is:",self.roomno)
        print("The room type is:",self.roomtype)

    def get_charge(self):
        return self.__charge
    def set_charge(self,charge):
        self.__charge=charge

    def calculate_charge(self,days):
        return self.__charge*days 

    def booking(self,days):
        try:
            if days<=0:
                raise ValueError("Invalid booking days")
            print("Booking succeessfull for",days, "days")
        except ValueError as e:
            print("Error",e) 
    def date(self):
        date=datetime.datetime.now()   
        print("The booking date is",date)          
    def reservation(room_no):
        print("Room 1 reserved")
        time.sleep(2)
        print("Room 2 reserved")
        time.sleep(3)
    def __add__(self,other):
        return self.__charge+other.__charge      
r1=Room(101,"AC",1000)
r1.display()     
r2=Room(102,"Non ac",500)
print("Old charge",r1.get_charge())
r1.set_charge(3300)
print("New charge",r1.get_charge())

print("the total bill is ",r1.calculate_charge(3)) 
r1.booking(-2)
r1.date()

t1=threading.Thread(target=r1.reservation(),args=(101,))    
t1.start()
total=r1+r2
print("charges",total)