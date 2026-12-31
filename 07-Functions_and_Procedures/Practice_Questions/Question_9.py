# Q. A global variable CallCount starts at 0. Write a procedure Greet(Name) that adds 1 to CallCount and outputs Hello Name . The main program inputs how many names, greets each, then outputs Calls: and CallCount.

CallCount = 0

def Greet(Name):
    global CallCount
    CallCount += 1
    print("Hello", Name)

index = int(input("How many name do you want to input: "))

for i in range(index):
    name = input("Enter the name: ")
    Greet(name)

print("Calls:", CallCount)    
