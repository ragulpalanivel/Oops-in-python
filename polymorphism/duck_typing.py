class Duck:
    def swim(self):
        print("I am duck i can swim")
    
    def speaks(self):
        print("Quack Quack")

class Dog:
    def swim(self):
        print("I am dog i can swim")
    
    def speaks(self):
        print("woah Woah")
        
class Person:
    def swim(self):
        print("I am person i can swim")
        
def display(obj):
    obj.swim()
    obj.speaks()
    print("Displayed")
d=Duck()
d2=Dog()
p=Person()
display(d)
display(d2)
display(p)
    
