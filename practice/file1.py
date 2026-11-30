class myclass():
    def __init__(self,name):
        self.name=name
    def greet(self):
        print("hello",self.name)    
n1=myclass("alisha")
print(n1.greet())        