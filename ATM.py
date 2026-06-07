balance= 10000
pin = 124421
attempts = 0
while attempts<3:
    user_pin = int(input("Enter your pin no. :"))
    if user_pin == pin:
        print("login successful")
        print("1.cheak balance")
        print("2.deposit money")
        print("3.withdraw money")
        print("4.exit")
        choice = input("Enter your chioce: ")
        if choice == "1":
            print("your balance is: ",balance)
        elif choice == "2":
            amount = int(input("Enter amount: "))
            balance += amount    
            print("Updated balance: ",balance)

        elif choice == "3":
            amount = int(input("Enter amount: "))
            
        
            if balance >= amount:
                print("sufficient balance.")
                balance -= amount
                print("Withdrawal successful.current balance: ",balance)
            else:
                print("insufficient balance.")
                print("balance is: ",balance)

        elif choice == "4":
            print("Exit")
         
        else:
            print("Give only no. in the option..")
        break
                
        
    else:
        attempts += 1
        
        if attempts < 3:
            print("Wrong pin.Try again.")
        else:
            print("Card Block...")
