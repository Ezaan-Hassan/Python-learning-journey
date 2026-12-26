# FOR LOOP
for x in range(10):
    print(x)          # prints 0-9
#--------------------------------------

for x in range(10):
    count = x + 1
    name = input(f"Enter name {count}: ")
    print("Good Morning", name)
#--------------------------------------

# CONTROLLING INDEX RANGE:
for x in range(1, 11):      # prints 1-10
    print(x)
#--------------------------------------

for x in range(0, 11, 2):       # prints even numbers from 0-10
    print(x)
#--------------------------------------

# WHILE LOOP
index = 0

while index < 10:       # prints "Hello" 10 times
    print("Hello")
    index = index + 1
#--------------------------------------

# FLAG LOOPING:
sum = 0
flag = True

while flag == True:
    num = float(input("Enter your number: "))
    if num == 0:
        flag = False
    else:
        sum = sum + num

print("Sum is:", sum)
#--------------------------------------