class ItVedant:
    branch="Bangalore"
    def __init__(self,name,dept,age):
        self.name=name
        self.dept=dept
        self.age=age
        
    def display(self,experience):
        print(f"Iam {self.name} from {self.dept} department i have {experience} experience")
        
    def update_branch(self,branch):
        self.branch=branch
        
staff_1=ItVedant("Murali","Front-end","40")
print(staff_1.name)
staff_1.display("15")

staff_1.update_branch("chennai")
print(staff_1.branch)


