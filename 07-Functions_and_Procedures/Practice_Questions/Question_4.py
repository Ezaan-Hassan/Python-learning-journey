# Q. Write a procedure DrawLine(Length, Symbol) that outputs Symbol repeated Length times on one line. The main program inputs a length and a symbol and calls it twice: once with them, once with the length doubled.
def DrawLine(Length, Symbol):
    Output = ""
    for index in range(Length):
        Output = Output + Symbol
    print(Output)

L = int(input("Enter the length: "))
S = input("Enter the symbol: ")

DrawLine(L, S)
DrawLine(L * 2, S)
