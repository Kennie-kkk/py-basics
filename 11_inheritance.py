class Person:
    def _init_(self, name):
        self.name = name

class Teacher(Person):
    def _init_(self, name, subject):
        super()._init_(name)
        self.subject = subject

    def teach(self):  # 1 usage
        print(f"{self.name} is teaching {self.subject}")

class Student(Person):  # 1 usage
    def _init_(self, name, grade):
        super()._init_(name)
        self.grade = grade

    def study(self):  # 1 usage
        print(f"{self.name} is studying in {self.grade}")

# Example usage
t1 = Teacher(name="Erick", subject="Python programming")
t1.teach()

s1 = Student(name="Merry", grade="Grade 10")
s1.study()