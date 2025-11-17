# Simple OOP example - a class and an object

class Student:
    # Constructor - runs when you create an object
    def __init__(self, name, score):
        self.name = name
        self.score = score

    # Method to display info
    def display(self):
        print(f"Name: {self.name}, Score: {self.score}")

    # Method to check if student passed
    def check_pass(self):
        return self.score >= 50

# Create objects (instances)
s1 = Student("Alice", 85)
s2 = Student("Bob", 40)

# Use the methods
s1.display()
print(f"Alice passed: {s1.check_pass()}")

s2.display()
print(f"Bob passed: {s2.check_pass()}")