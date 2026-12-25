# Write a program which accepts one number and prints all Odd number till that number

def ChkPrime(A):
    if(A <= 1):
        return False
    for i in range(2,(A//2)+1):
        if(A % i == 0):
            return False

    return True
    
def main():
    iNo = int(input("Enter number :"))
    iRet = ChkPrime(iNo)

    if(iRet == True):
        print("It is prime number")
    else:
        print("It is not prime number")
    
if __name__ == "__main__":
    main()