def l(x,y):
    res = 1
    while y > 0:
        if y % 2 == 0:
            x = x*x
            y>>=1
        else:
            res = res * x
            y = y - 1
    return res

x = int(input("Enter the base number: ")) 
y = int(input("Enter the exponent number: ")) 

print("Total:",l(x,y))