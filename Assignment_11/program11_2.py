# Write a program which accepts one number and prints count of digits in that number

def Count(A):
    iCount = 0
    iDigit = 0

    while(A != 0):
        iDigit = A % 10
        iCount = iCount+1
        A = A//10
    return iCount
    
def main():
    iNo = int(input("Enter number :"))
    iRet = Count(iNo)

    print("count is :",iRet)   
    
if __name__ == "__main__":
    main()