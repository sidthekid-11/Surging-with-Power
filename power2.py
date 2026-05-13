def p2(number):
    if number == 0:
        return 0 
    if (number &(~(number - 1)) == number):
        return 1
    return 0

number = int(input("Enter a number: ")) 

if p2(number):
    print("This is a power of 2")
else:
    print("This is not a power of 2")