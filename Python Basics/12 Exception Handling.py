# ATM Withdrawal

balance = 5000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount > balance:
        print("Insufficient Balance")
    else:
        balance = balance - amount
        print("Withdrawal Successful")
        print("Remaining Balance:", balance)

except ValueError:
    print("Please enter a valid number")
