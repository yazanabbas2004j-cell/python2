#!/usr/bin/env python3
number1=int(input("Enter first number"))
print(number1)
number2=int(input("Enter secound number"))
print(number2)
result=number1*number2
print(f"{number1} x {number2} = {result}")
print(result)
if result > 0 :
    print("The result is positive .")
elif result < 0 :
    print("The result is negative .")
else:
    print("The result is positive and negative.")
    