class Human:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def showDetails(self):
        print(f"name: {self.name}, age: {self.age}")   
    def eat(self):
        print("I can eat")
    
class Male(Human):
    def __init__(self, name, age,location):
        Human.__init__(self, name, age)
        self.location=location
    
    def sleep(self):
        print("I can sleep")
        
class Female(Human):
    def __init__(self, name, age,Can_dance):
        Human.__init__(self, name, age)
        self.dance=Can_dance
    
    def work(self):
        print("I can work")
    
female_1=Female("Kanishka",22,"No-dance")
# print(female_1.name)
male_1=Male("Ragul",25,"blr")
print(male_1.location)
print(female_1.dance)
female_1.showDetails()