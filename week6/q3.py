class StudentResult:
    def __init__(self, name, age, average_grade):
        self.name = name
        self.age = age
        self.average_grade = average_grade

    def has_passed(self):
        return self.average_grade >= 50


result1 = StudentResult("robin", 20, 81.6)
result2 = StudentResult("lily", 22, 61.6)
result3 = StudentResult("alison", 21, 45.0)

results = [result1, result2, result3]

for result in results:
    if result.has_passed():
        print(result.name)