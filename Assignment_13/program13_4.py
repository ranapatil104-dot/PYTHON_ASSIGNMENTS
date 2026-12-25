#accept one number from user print its binary equivalent

Value = int(input("Enter a number :"))
rem = 0
binary_q = 0
binary = 0

while(Value != 0):
    rem = Value % 2
    binary_q = binary_q * 10 +rem
    Value = Value // 2

while(binary_q != 0):
    rem = binary_q % 10 
    binary = binary * 10 +rem
    binary_q = binary_q // 10

print("Binary equivalent is :",binary)