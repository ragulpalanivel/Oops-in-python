class Student:
    def __init__(self,name,id,dept):
        self.name=name
        self.id=id
        self.dept=dept
    
    def display(self):
        print(f"Hi my self {self.name} from {self.dept} department")
        

s1=Student("Ragul",10,"Cse")
s1.display()