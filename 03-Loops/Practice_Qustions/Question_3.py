# Q. Input integers until 0 is entered (0 is not data). Output the largest value, or No data if 0 came first. Values may be negative.
num = int(input("Enter an integer value: "))

if num == 0:
    print("No data")
else:
    largest = num
    while num != 0:
        if num > largest:
            largest = num
        num = int(input("Enter an integer value: "))
    print("Largest value is:", largest)
#------------------------------------------------------
