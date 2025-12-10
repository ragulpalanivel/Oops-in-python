class Human:
    def __init__(self,heart):
        print("Calling in_int from human")
        self.num_eyes=2
        self.num_nose=1
        self.heart=heart
    
    def eat(self):
        print("I can eat")
    def work(self):
        print("I can code")

class Male:
    def __init__(self,name):
        print("calling in_it from Male")
        super()
        self.name=name
          
    def work(self):
        print("I can work")

class Boy(Human,Male):
    def __init__(self,name,heart,language):
        Human.__init__(self,heart)
        Male.__init__(self,name)
        self.language=language
    def play(self):
        print("I can play")
        
    def work(self):
        print("I can test")
        
    def display(self):
        print(f"Hi iam {self.name} and iam having {self.heart} heart and i know {self.language} programming language")
        
        
        
boy_1=Boy("Ragul",1,"Python")
# boy_1.work()
# Male.work(boy_1)
# print(Boy.mro())
# print(boy_1.name)
# print(boy_1.heart)
boy_1.display()
