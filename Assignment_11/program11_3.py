# Write a program which accepts one number and prints sum of digits in that number

def CountSum(A):
    iDigit = 0
    iSum = 0

    while(A != 0):
        iDigit = A % 10
        iSum = iSum + iDigit
        A = A//10
    return iSum
    
def main():
    iNo = int(input("Enter number :"))
    iRet = CountSum(iNo)

    print("sum is :",iRet)   
    
if __name__ == "__main__":
    main()