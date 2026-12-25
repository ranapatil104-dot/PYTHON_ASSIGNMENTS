# Accept Marks from user and display grade

Marks = int(input("Enter marks :"))

if(Marks >= 75):
    print("Distinction")
elif(Marks >= 60):
    print("First Class")
elif(Marks >= 50):
    print("Second Class")
else:
    print("Fail")