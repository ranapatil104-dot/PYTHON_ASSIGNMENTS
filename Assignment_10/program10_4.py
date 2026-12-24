# Write a program which accepts one number and prints all Even number till that number

def Even(A):
    for i in range(1,A+1):
        if(i % 2 == 0):
            print(i)

def main():
    Even(10)
    
if __name__ == "__main__":
    main()