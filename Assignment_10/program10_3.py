# Write a program which accepts one number and prints Factorial of that numbers

def Fact(A):
    iFact = 1
    for i in range(1,A+1):
        iFact = iFact * i

    return iFact

def main():
    iRet = Fact(5)
    print("Factorial is :",iRet)

if __name__ == "__main__":
    main()