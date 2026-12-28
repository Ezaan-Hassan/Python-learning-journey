# Q. Create an integer based array of 500 rows and 30 columns of integer. Assign values from the user in each place.
Array = [[0] * 30 for i in range(500)]

for row in range(500):
    for col in range(30):
        Array[row][col] = int(input("Enter your values: "))

        