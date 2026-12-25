# Write a program which accepts one number and prints reverse of that number

def Reverse(A):
    iDigit = 0
    iReverse = 0

    while(A != 0):
        iDigit = A % 10
        iReverse = iReverse*10 +iDigit
        A = A//10

    return iReverse

    
def main():
    iNo = int(input("Enter number :"))
    iRet = Reverse(iNo)

    print("Reverse number is :",iRet)   
    
if __name__ == "__main__":
    main()