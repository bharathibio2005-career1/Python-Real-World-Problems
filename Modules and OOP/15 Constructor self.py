# Constructor and self

class Customer:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Customer Name:", self.name)
        print("Age:", self.age)

customer1 = Customer("Bharathi", 20)
customer1.display()
