# Electricity Bill Calculation

def calculate_bill(units):
    bill = units * 5
    return bill

units = 100

total = calculate_bill(units)

print("Electricity Units:", units)
print("Total Bill: Rs.", total)
