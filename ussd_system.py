code = "*555#"
balance = 1000
i = 1
count = 3
print("Dail *555#")
while i <= count:
    user = input("Enter the code: ")
    
    if user == code:
        while True:
            print(f"\nYour Balance: {balance}")
            print("""
            1. Buy Airtime
            2. Buy Data
            3. Borrow
            4. Check Balance
            6. Exit
            """)
            choice = input("Select an option: ")
            
            if choice == "1":
                print("""
		1. N100. 
		2. N200. 
		3. N500""")
                amt_choice = input("Select amount: ")
                amounts = {"1": 100, "2": 200, "3": 500}
                if amt_choice in amounts and amounts[amt_choice] <= balance:
                    balance -= amounts[amt_choice]
                    print(f"airtime {amounts[amt_choice]}. New balance: ₦{balance}")
                else:
                    print("Insufficient balance or invalid option.")
            
            elif choice == "2":
                print("""
		1. N200. 
		2. N500. 
		3. N1000""")
                amt_choice = input("Select amount: ")
                amounts = {"1": 200, "2": 500, "3": 1000}
                if amt_choice in amounts and amounts[amt_choice] <= balance:
                    balance -= amounts[amt_choice]
                    print(f"data N{amounts[amt_choice]}. New balance: N{balance}")
                else:
                    print("Insufficient balance or invalid option.")
            
            elif choice == "3": 
                print("""
		1. Borrow Airtime
		2. Borrow Data""")
                b_choice = input("Select: ")
                if b_choice == "1":
                    print("""
		    1. N100. 
		    2. N200. 
		    3. N500""")
                    amt_choice = input("Select amount: ")
                    amounts = {"1": 100, "2": 200, "3": 500}
                    if amt_choice in amounts:
                        balance += amounts[amt_choice]
                        print(f"borrowed airtime {amounts[amt_choice]}. New balance: {balance}")
                elif b_choice == "2":
                    print("""
		    1. N200. 
		    2. N500. 
		    3. N1000""")
                    amt_choice = input("Select amount: ")
                    amounts = {"1": 200, "2": 500, "3": 1000}
                    if amt_choice in amounts:
                        balance += amounts[amt_choice]
                        print(f"borrowed data N{amounts[amt_choice]}. New balance: N{balance}")
            
            elif choice == "4":
                print(f"Your current balance is ₦{balance}")
            
            elif choice == "6":
                break
            else:
                print("Invalid selection.")
        break
    else:
        print("Invalid code.")
    i += 1

