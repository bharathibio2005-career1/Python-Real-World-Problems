# Instance and Class Variables

class Employee:
    company = "Google"  # Class variable

    def __init__(self, name, salary):
        self.name = name       # Instance variable
        self.salary = salary   # Instance variable

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)
        print("Company:", self.company)

emp1 = Employee("Bharathi", 25000)
emp2 = Employee("Priya", 30000)

emp1.display()
print()
emp2.display()
