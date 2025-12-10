class StudentDetails:
    college="Skct"
    def __init__(self,name,address):
        self.name=name,
        self.address=address
        
    def display(self,subject):
        print(f"Hi I am {self.name} iam from {subject}")
        
    def update_college(self,college):
        self.college=college
        
StudentDetails1=StudentDetails("Ragul","Bangalore")
print(StudentDetails1.college)

StudentDetails2=StudentDetails("Kanishka","Bangalore")
print(StudentDetails2.college)
StudentDetails2.display("Java")


StudentDetails1.update_college("Skcet")
print(StudentDetails1.college)



        