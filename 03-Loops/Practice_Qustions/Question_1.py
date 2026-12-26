# Q. Input 5 numbers from the user and print how many are positive and how many are negative numbers.
pcount = 0
ncount = 0

for x in range(5):
    num = float(input("Enter number: "))
    if num > 0:
        pcount = pcount + 1
    else:
        ncount = ncount + 1

print("Count of positive numbers:", pcount)
print("Count of negative numbers:", ncount)
