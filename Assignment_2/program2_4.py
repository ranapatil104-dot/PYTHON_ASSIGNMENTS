# Assignment 2  
# Question 2: Demonstrate the difference between a = 10, b = 10 and a = [10], b = [10] using id().

a = 10
b = 10

print("Integer Assignment:")
print("ID of a:", id(a))
print("ID of b:", id(b))
print("Are both IDs same?", id(a) == id(b))

print("\nList Assignment:")

a = [10]
b = [10]

print("ID of a:", id(a))
print("ID of b:", id(b))
print("Are both IDs same?", id(a) == id(b))