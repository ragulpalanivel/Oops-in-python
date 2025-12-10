class college():
    def __init__(self,name,age,phone_number):
        print("Calling from super class")
        self.name=name
        self.age=age
        self.phone_number=phone_number
    def DisplayItem(self):
        print(f"My name {self.name} and age {self.age} and my phone number {self.phone_number}")
        
class student(college):
    def __init__(self, name, age, phone_number,student_id):
        print("Calling from student class")
        super().__init__(name, age, phone_number)
        self.student_id=student_id
        
class faculty(college):
    def __init__(self, name, age, phone_number,salary):
        print("Calling from student class")
        super().__init__(name, age, phone_number)
        self.salary=salary

student_1=student("Ragul",23,7708543244,151)
faculty_1=faculty("kanishka",30,9080300063,10000)
print(student_1.name)
print(faculty_1.salary)
faculty_1.DisplayItem()