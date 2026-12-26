# Q. Input a positive integer n. Use a count-controlled loop to output the sum 1² + 2² + … + n².
sum = 0

n = int(input("Enter a positive integer n: "))

for x in range(1, n + 1):
    sum = sum + x**2

print(sum)
#--------------------------------------------------