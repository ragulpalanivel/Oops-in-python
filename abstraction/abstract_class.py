from abc import ABC,abstractmethod

class vehicle(ABC):
    def __init__(self,n):
        self.tyres=n
    @abstractmethod
    def start(self):
        pass
    def display(self):
        print("Hi I am calling from vehicle class")
        
