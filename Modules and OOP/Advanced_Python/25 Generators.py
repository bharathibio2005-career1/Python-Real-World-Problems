# Generators

def ticket_numbers():
    yield 101
    yield 102
    yield 103

for ticket in ticket_numbers():
    print("Ticket Number:", ticket)
