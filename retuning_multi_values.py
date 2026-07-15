def arithmetic(num1,num2):
    sum = num1 + num2
    sub = num1 - num2
    mul = num1 * num2
    return sum , sub , mul

val1 = int(input("enter a value: "))
val2 = int(input("enter b value: "))

sum , sub , multi = arithmetic(val1,val2)
print(f"sum of {val1} and {val2} is {sum}")
print(f"subtraction of {val1} and {val2} is {sub}")
print(f"multiplication of {val1} and {val2} is {multi}")