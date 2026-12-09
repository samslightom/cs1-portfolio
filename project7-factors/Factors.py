#Factors

"""This prgoram prompts the user for values of three input variables and
will print the factors for the three variables in columns"""

factor1  = 0

start = int(input("Enter a starting number:"))

incr = int(input("Enter increment:"))

numrows = int(input("Enter number of rows:"))
print("Number \t Factors")

incdec = 1
while incdec <= numrows:
    print(start, end = "\t \t")
    factor1 = 1


    while factor1 <= start:
        
        if start % factor1 == 0:
            print(factor1, end = "\t")
        factor1 = factor1 + 1
    incdec = incdec + 1
    start = start + incr
  
    print()