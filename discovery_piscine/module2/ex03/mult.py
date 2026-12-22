#!/usr/bin/env python3
num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
ans= num1*num2

if ans>0:
	print(num1,"*", num2, "=", ans)
	print("The result is positive")
elif ans<0:
	print(num1,"*", num2, "=", ans)
	print("The result is negative")
else:
	print(num1,"*", num2, "=", ans)
	print("The result is positive and negative")
