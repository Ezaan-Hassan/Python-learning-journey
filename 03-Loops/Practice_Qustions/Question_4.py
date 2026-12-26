# Q. Keep inputting a number until it is between 1 and 10 inclusive, outputting Out of range after each bad one. Then output Accepted and the number.

# METHOD 1:
num = int(input("Enter a number between 1 and 10 inclusive: "))

while num < 1 or num > 10:
    print("Out of range")
    num = int(input("Enter a number between 1 and 10 inclusive: "))
    
print("Accepted", num)
#------------------------------------------------------------------------  

# METHOD 2:
while True:
    number = int(input())
    if 1 <= number <= 10:
        break
    print("Out of range")
print("Accepted", number)
#------------------------------------------------------------------------

