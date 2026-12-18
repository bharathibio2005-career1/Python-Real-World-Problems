# Decorators

def my_decorator(function):

    def wrapper():
        print("Welcome to Online Shopping")
        function()

    return wrapper

@my_decorator
def shopping():
    print("Shopping Started")

shopping()
