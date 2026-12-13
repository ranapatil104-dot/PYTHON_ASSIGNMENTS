# Assignment 1
# Question 9: What will happen if indentation is not maintained properly? Explain with a small code snippet.

num = 10

if num > 5:
print("Number is greater than 5")

# Explanation:
# 1. The print() statement is not indented inside the if block.
# 2. Python expects an indented statement after the if condition.
# 3. Therefore, Python generates an IndentationError.


# Assignment 1
# Question 9: What will happen if indentation is not maintained properly? Explain with a small code snippet.

num = 10

if num > 5:
    print("Number is greater than 5")
    print("Correct indentation is maintained inside the if block")

print("Program executed successfully")

# Explanation:
# 1. Python uses indentation (spaces or tabs) to define blocks of code.
# 2. The print() statements inside the if block are indented using 4 spaces.
# 3. Since num is 10, the condition num > 5 evaluates to True.
# 4. Therefore, both print() statements inside the if block are executed.
# 5. The last print() statement is outside the if block, so it executes independently.
# 6. If indentation is not maintained properly, Python may generate an IndentationError.