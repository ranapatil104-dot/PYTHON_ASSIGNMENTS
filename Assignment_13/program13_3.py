#accept one number from user and check whether it is perfect number or not

Value = int(input("Enter a number :"))

iCnt = 1
iSum = 0

while(iCnt < Value ):
    if(Value % iCnt == 0):
        iSum = iSum + iCnt
    iCnt = iCnt + 1

if(Value == iSum):
    print("It is Perfect Number")
else:
    print("It is Not Perfect Number")