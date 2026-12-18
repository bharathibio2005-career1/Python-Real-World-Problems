# File Handling

file = open("student.txt", "w")

file.write("Name: Bharathi\n")
file.write("Course: Python\n")
file.write("Mark: 90")

file.close()

file = open("student.txt", "r")

print(file.read())

file.close()
