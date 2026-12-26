# Q. Ask three numbers from the user and print the largest number.
Num1 = float(input("Enter your first number: "))
Num2 = float(input("Enter your second number: "))
Num3 = float(input("Enter your third number: "))

if Num1 > Num2 and Num1 > Num3:
    print(Num1, "is the largest number")
elif Num2 > Num1 and Num2 > Num3:
    print(Num2, "is the largest number")
else:
    print(Num3, "is the largest number")

