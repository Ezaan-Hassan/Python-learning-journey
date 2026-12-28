# CREATING AN ARRAY WITH 5 ROWS AND 4 COLUMNS
Array = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

# ASSIGNING/ACCESSING INDIVISUAL ELEMENTS 
Array[3][2] = 5     # storing 5 in row number 3 and column number 2


# PRINTING VALUES IN THE ARRAY
for rows in range(5):
    print(Array[rows])


# ACCESSING ELEMENTS IN LOOP
for row in range(5):
    for col in range(4):
        Array[row][col] = 1     # stores '1' in every place in the array

# CREATING AN ARRAY WITH 500 ROWS AND 40 COLUMNS
EmptyArray = [[""] * 40 for index in range(500)]

