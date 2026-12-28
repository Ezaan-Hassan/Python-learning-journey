# Q. Declare an array of 5 integers. Input the 5 values into it, then output Total: and Average: (the average to 1 decimal place).
Numbers = []

for _ in range(5):
    Numbers.append(0)

for index in range(5):
    Numbers[index] = int(input("Enter 5 numbers: "))

sum = 0
for value in Numbers:
    sum = sum + value

avg = sum/5

print("Total:", sum)
print("Average:", round(avg, 1))
