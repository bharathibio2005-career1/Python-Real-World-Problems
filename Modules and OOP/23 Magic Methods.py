# Magic (Dunder) Methods

class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Product: {self.name}, Price: Rs.{self.price}"

product1 = Product("Laptop", 50000)

print(product1)
