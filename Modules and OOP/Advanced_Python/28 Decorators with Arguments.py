# Decorators with Arguments

def my_decorator(function):

    def wrapper(name):
        print("Welcome", name)
        function(name)

    return wrapper

@my_decorator
def order(name):
    print(name, "your order is confirmed")

order("Bharathi")
