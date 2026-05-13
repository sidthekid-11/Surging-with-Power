def p4(number):
    if number <= 0:
        return False 
    if (number & (number - 1)) != 0:
        return False
    count = 0
    while number > 1:
        number >>= 1
        count+=1
    return count % 2 == 0

number = int(input("Enter a number: ")) 

if p4(number):
    print("This is a power of 4")
else:
    print("This is not a power of 4")