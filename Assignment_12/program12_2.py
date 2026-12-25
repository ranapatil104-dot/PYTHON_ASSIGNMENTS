#accepts one number from user and print its factore

Value = int(input("Enter a number :"))
iCnt = 1
while(iCnt <= Value):
    if(Value % iCnt == 0):
        print(iCnt)
    iCnt = iCnt+1