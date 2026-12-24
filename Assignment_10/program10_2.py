# Write a program which accepts one number and prints sum of first N natural numbers

def Sum(A):
    iSum = 0
    for i in range(1,A+1):
        iSum = iSum + i

    return iSum

def main():
    iRet = Sum(5)
    print("Sum is :",iRet)

if __name__ == "__main__":
    main()