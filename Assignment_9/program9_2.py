#write a program which contains one function which accepts two number and prints greater number

def ChkGreater(A,B):
    if(A > B) :
        print(A,"is greater number")
    else :
        print(B,"is greater number")

def main():
    ChkGreater(12,21)

if __name__ == "__main__":
    main()