from abstract_class import vehicle
class bike(vehicle):
    def __init__(self,n,color):
        super().__init__(n)
        self.color=color
    def start(self):
        print("start with kick")
        
class scooty(vehicle):
    def __init__(self,n,color):
        super().__init__(n)
        self.color=color
    def start(self):
        print("start with self")
        
class car(vehicle):
    def __init__(self,n,gear):
        super().__init__(n)
        self.gears=gear
    def start(self):
        print("start with touch")
        
    def display(self):
        print(f"My car having {self.gears} gears")