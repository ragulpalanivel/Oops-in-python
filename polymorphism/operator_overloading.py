# class Complexnumber:
#     def __init__(self,r,i):
#         self.real=r
#         self.imagine=i
        
# c1=Complexnumber(1,2)
# c2=Complexnumber(4,5)
# print(c1+c2)


# class Complexnumber:
#     def __init__(self,r,i):
#         self.real=r
#         self.imagine=i
        
#     def __add__(self,other):
#         return f"{self.real+other.real} + {self.imagine+other.imagine}"
        
# c1=Complexnumber(1,2)
# c2=Complexnumber(4,5)
# print(c1+c2)

# class Complexnumber:
#     def __init__(self,r,i):
#         self.real=r
#         self.imagine=i
        
#     def __add__(self,other):
#         return str(self.real+other.real) +  (self.imagine+other.imagine)
        
# c1=Complexnumber("Ragul","Vigneshwaran")
# c2=Complexnumber("Palanivel","Palanivel")
# print(c1+c2)


class Student:
    def __init__(self,name,age):
        self.age=age
        self.name=name
        
    def __gt__(self,other):
        if self.age>other.age:
            return True
        else:
            return False
s1=Student("ragul",24)
s2=Student("Ram",25)

if s1>s2:
    print(f"{s1.name} wiil pay the bill")
else:
    print(f"{s2.name} wiil pay the bill")