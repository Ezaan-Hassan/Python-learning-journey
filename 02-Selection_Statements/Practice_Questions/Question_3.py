# Q. Input a temperature (REAL). Output Cold below 10, Mild from 10 up to but not including 25, and Hot from 25.
temperature = float(input("Enter the temperature: "))
if temperature < 10:
    print("Cold")
elif temperature >= 10 and temperature < 25:
    print("Mild")
else:
    print("Hot")

