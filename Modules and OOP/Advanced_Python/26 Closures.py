# Closures

def customer(name):

    def display():
        print("Customer Name:", name)

    return display

my_customer = customer("Bharathi")

my_customer()
