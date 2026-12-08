### -------------------- PYATM Banking System ------------------ ###

balance = 10000
crt_pin = 2908

print("================ Welcome to PyATM ===============")

pin = int(input("Enter your Pin: "))

if pin == crt_pin:
    while True:

        print("\n============ ATM Menu =============")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")


        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Check your balance: ", balance)

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Money deposited Successfully!")
                print("Updated balance: ",balance)
            else:
                print("Enter a valid amount")
        elif choice == 3:
            amount = float(input("Enter withdrawl amount: "))

            if amount <= 0:
                print("Enter a valid amount")

            elif amount <= balance:
                balance -= amount
                print("Please collect your cash! ")
                print("Remaining balance: ",balance)
            else:
                print("Insufficient balance!")
        elif choice == 4:
            print("Thank you for using PyATM!")

            break

        else:
            print("Invalid Choice")

else:
    print("Incorrect Pin!")
    


                

            

      
        

