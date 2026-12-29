# Q. Declare an array of 5 integers. Input the 5 values into it, then output Total: and Average: (the average to 1 decimal place).
Numbers = []
sum = 0

for _ in range(5):
    Numbers.append(0)

for index in range(5):
    Numbers[index] = int(input("Enter 5 numbers: "))
    sum = sum + Numbers[index]

avg = round(sum/5, 1)

print("Total:", sum)
print("Average:", avg)
