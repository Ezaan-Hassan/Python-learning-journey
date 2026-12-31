# BUBBLE SORT
array = [10, 5, 6, 7, 1, 12, 13, 15, 21, 8]

def bubbleSort():
    boundary = len(array) - 1
    noSwap = False

    while noSwap == False:
        noSwap = True
        for index in range(0, boundary):
            if array[index] > array[index + 1]:
                temp = array[index]
                array[index] = array[index + 1]
                array[index + 1] = temp
                noSwap = False
        boundary = boundary - 1
#end of function

bubbleSort()
print(array)
