# Write a program which accepts one number and check whether it is pallindrome or not

def ChkPallindrome(A):
    iDigit = 0
    iReverse = 0
    temp = A
    while(temp != 0):
        iDigit = temp % 10
        iReverse = iReverse*10 +iDigit
        temp = temp//10

    if(iReverse == A):
        return True
    else:
        return False
    
def main():
    iNo = int(input("Enter number :"))
    iRet = ChkPallindrome(iNo)

    if(iRet == True):
        print("It is pallindrome")
    else:
        print("It is Not Pallindrome")
    
if __name__ == "__main__":
    main()