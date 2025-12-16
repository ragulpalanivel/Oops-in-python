class Student:
    def __init__(self,name,id,age):
        self.name=name
        self._id=id
        self.__age=age
    def get_age(self):
        return self.__age
    def set_age(self,age):
        if age > 35:
            print("Enter age below 35")
        else:
            self.__age =age
    def display(self):
        print(self.name , self._id , self.__age)
            
s1=Student("Ragul",51,24)
print(s1.get_age())
s1.set_age(34)
print(s1.get_age())
s1.display()
