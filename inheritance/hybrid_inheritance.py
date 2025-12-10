class Unversity():
    def showDetails(self):
        print("My unversity name is Sri Krishna")
        
class Course(Unversity):
    def showDetails(self):
        print("My course name is B.E")
        
class Branch(Unversity):
    def showDetails(self):
        print("My branch name is Computer science")
        
class student(Course,Branch):
    def showDetails(self):
        print("Student name is ")
    
class Faculty(Branch):
    def showDetails(self):
        print("Iam Faculty")
        
university_1=Unversity()
Course_1=Course()
Branch_1=Branch()
student_1=student()
print(student.mro())