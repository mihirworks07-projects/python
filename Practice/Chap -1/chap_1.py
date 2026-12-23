spend = int(input("The amount to be spend: "))
balance = 1000
if (spend<= balance):
    balance-= spend
    print("Balance left: ",balance)
else:

    print("no balance" )
    
