class Student:
    def __init__(self,name,id):
        self.name=name
        self._id=id
    def display(self):
        print(f"Hi my self {self.name} from cse department my id is {self._id}")
   
class Branch(Student):
    pass 

b1=Branch("Ragul", 51)
b1.name="Damall"
b1.display()