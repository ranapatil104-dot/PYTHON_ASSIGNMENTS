# Assignment 3
# Write a program that display type, memory address and size in bytes of variable entered by user

import sys

value = input("Enter the value :")

print("Type :",type(value))
print("Memory Address :",id(value))
print("Size in bytes :",sys.getsizeof(value))