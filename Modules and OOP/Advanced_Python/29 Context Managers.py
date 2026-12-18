# Context Managers

with open("shopping.txt", "w") as file:
    file.write("Welcome to Online Shopping")

with open("shopping.txt", "r") as file:
    print(file.read())
