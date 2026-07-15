P = float(input("enter price value: ")) 
T = float(input("enter time value: ")) 
R = float(input("enter rate of interest value: ")) 

amount = P * (1 + R/100) ** T
cd = amount - P
print("compound interest is: ", cd)