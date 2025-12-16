class Father:
    def sleep(self):
        print("Between 10PM to 5AM")
    def eat(self):
        print("Between 7AM to 8AM")   
class Son(Father):
    def sleep(self):
        print("Between 12AM to 8AM")
        super().sleep()
    
s1=Son()
s1.sleep()