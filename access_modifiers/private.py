class Student:
    def __init__(self,name,id,age):
        self.name=name
        self._id=id
        self.__age=age
    def display(self):
        print(f"Hi my self {self.name} from cse department my age is {self.__age}")
   
class Branch(Student):
    pass 

b1=Branch("Ragul",51,24)
b1.display()
# print(dir(b1)) # by using ths we can access the private methods
print(b1._Student__age)
