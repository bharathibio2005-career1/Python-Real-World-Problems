# Dataclasses

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: int
    quantity: int

product1 = Product("Laptop", 50000, 2)

print("Product Name:", product1.name)
print("Price:", product1.price)
print("Quantity:", product1.quantity)
