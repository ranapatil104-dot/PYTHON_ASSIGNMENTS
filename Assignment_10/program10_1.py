# Write a program which accepts one number and prints multiplication table of that number

def Table(A):
    for i in range(1,11):
        print(A*i)

def main():
    Table(5)

if __name__ == "__main__":
    main()