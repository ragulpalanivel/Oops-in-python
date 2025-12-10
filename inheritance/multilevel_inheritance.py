class Human(object):
    def __init__(self,heart):
        self.eyes=2
        self.heart=heart
        
    def eat(self):
        print("I can eat")
    def work(self):
        print(" I can Code")
        
class Male(Human):
    def __init__(self,name):
        self.name=name
    
    
    def sleep(self):
        print("I can sleep whole day")
        
class Boy(Male):
    def __init__(self,heart,name,place):
        Human.__init__(self,heart)
        Male.__init__(self,name)
        self.place=place
        
    
    def work(self):
        #Human.work(self)
        super().work()
        print(" I can Test")

class Programmer(Boy):
    def work():
        print(" I can write program")
        
boy_1=Boy(1,"Ragul","Banglore")
# boy_1.eat()
# boy_1.work()

# programmer_1=Programmer
# programmer_1.work()
print(boy_1.name,boy_1.heart,boy_1.place)
