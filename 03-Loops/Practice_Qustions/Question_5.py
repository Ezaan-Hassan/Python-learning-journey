# Q. Input n. Output an n × n multiplication grid: row r holds r×1 to r×n separated by single spaces.
n = int(input("Enter an integer value: "))

for r in range(1, n + 1):
    row = ""                       
    for c in range(1, n + 1):
        if c > 1:
            row = row + " " 
        row = row + str(r * c)
    print(row)

#--------------------------------------------------
