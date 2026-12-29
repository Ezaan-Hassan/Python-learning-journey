# Q. Create a function for average in which take sum and count as parameters and return the answer correct to 1 d.p.
def Average(sum, count):
    avg = round(sum/count, 1)
    return avg

ans = Average(54, 2)
print(ans) 