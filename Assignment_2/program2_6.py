# Assignment 2 
# Question 6: Write a program that accepts two numbers from user and prints their addition, subtraction, multiplication and division.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible (division by zero)")