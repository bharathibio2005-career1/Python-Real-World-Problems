# Multilevel Inheritance

class Person:
    def show_name(self):
        print("Name: Bharathi")

class Student(Person):
    def show_department(self):
        print("Department: IT")

class Result(Student):
    def show_mark(self):
        print("Mark: 85")

student1 = Result()
student1.show_name()
student1.show_department()
student1.show_mark()

print()

# Multiple Inheritance

class Sports:
    def play(self):
        print("Playing Cricket")

class Music:
    def sing(self):
        print("Singing a Song")

class StudentActivity(Sports, Music):
    pass

activity = StudentActivity()
activity.play()
activity.sing()
