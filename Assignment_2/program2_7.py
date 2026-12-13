# Assignment 2 
# Question 7: Demonstrate why input() returns a string and how to convert it into another data type.

a = input("Enter an integer: ")
b = float(input("Enter a decimal number: "))
c = input("Enter a string: ")

print("\nInteger Conversion:", int(a), type(int(a)))
print("Float Conversion:", b, type(b))
print("String:", c, type(c))