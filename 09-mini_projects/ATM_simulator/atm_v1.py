# PIN Checker
attempts = 2
pin = int(input("Enter your PIN: "))
if pin != 1234:
    for index in range(2):
        print("Wrong PIN!")
        print("Attempts left:", attempts)
        pin = int(input("Enter your PIN again: "))
        attempts = attempts - 1
        if pin == 1234:
            break
    if pin == 1234:
        print("Logged in")
        status = "allowed"
    else:
        print("Card blocked!")
        status = "blocked"
else:
    print("Logged In")
    status = "allowed"
#-------------------------------------------------------------------

# MENU
transaction = 0
balance = 5000
flag = False
if status != "blocked":
    while flag == False:
        print("1. Check balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        option = int(input("Enter the option number you want to select: "))
        if option == 1:
            print("Final balance:", balance)
        elif option == 2:
            deposit = int(input("Enter the amount you wish to deposit: "))
            while deposit <= 0:
                deposit = int(input("Enter valid amout, more than 0: "))
            balance = balance + deposit
            transaction = transaction + 1
        elif option == 3:
            withdraw = int(input("Enter the amount you wish to withdraw (It must be a multiple of 500): "))
            answer = withdraw % 500
            while withdraw <= 0 or withdraw > balance or answer != 0:
                withdraw = int(input("Enter valid amount you wish to withdraw: "))
                answer = withdraw % 500
            balance = balance - withdraw
            transaction = transaction + 1
        else:
            flag = True


#-------------------------------------------------------------------------------------------------------------

# PRINT FINAL BALANCE AND SUCCESSFUL TRANSACTION AFTER EXIT
print("Final balance:", balance)
print("Successful transaction count:", transaction)