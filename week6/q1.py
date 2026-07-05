class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    def average_grade(self):
        return sum(self.grades) / len(self.grades)


student1 = Student("ted", 20, [80, 75, 90])
student2 = Student("marshall", 22, [60, 55, 70])
student3 = Student("barney", 21, [45, 50, 40])

print(student1.average_grade())
print(student2.average_grade())
print(student3.average_grade())