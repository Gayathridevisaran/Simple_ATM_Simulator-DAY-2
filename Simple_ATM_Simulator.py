# Simple ATM Simulator

pin = 1234
balance = 1000

entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    print("\nLogin Successful")
    
    print("\n1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        print("Your balance is:", balance)
        
    elif choice == 2:
        amount = int(input("Enter amount to withdraw: "))
        
        if amount <= balance:
            balance = balance - amount
            print("Please collect your cash.")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance.")
            
    elif choice == 3:
        amount = int(input("Enter amount to deposit: "))
        balance = balance + amount
        print("Amount deposited successfully.")
        print("New balance:", balance)
        
    else:
        print("Invalid choice.")
        
else:
    print("Incorrect PIN")