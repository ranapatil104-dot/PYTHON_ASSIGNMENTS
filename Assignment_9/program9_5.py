#write a program which contains one function which accept one number check whether it is divisible by 3 and 5

def Check(A):
    if((A % 3 == 0) & (A % 5 == 0)):
        return True
    else:
        return False

def main():
    bRet = Check(15)

    if(bRet == True):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()