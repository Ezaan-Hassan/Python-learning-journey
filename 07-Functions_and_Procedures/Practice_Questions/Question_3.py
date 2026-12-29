# Q. Create a function for finding the largest value in an array.
Array = [0] * 10
for index in range(10):
    Array[index] = int(input("Enter number you want to add in Array: "))

def Largest(array):
    largest = array[0]
    
    for index in range(1, len(array)):
        value = array[index]
        if  value > largest:
            largest = value

    print("Largest value in the array is:", largest)

Largest(Array)    
