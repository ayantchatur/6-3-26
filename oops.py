class Student:
    def __init__(self, name, grade, school_name):
        self.name = name
        self.grade = grade
        self.school_name = school_name
    
    def show_details(self):
        print(f"I am {self.name} from {self.school_name} in grade {self.grade}")

ayan=Student("Ayan", "9", "Irvington High School")
ayan.show_details()
leo=Student("Leo", "9", "IHS")
leo.show_details()