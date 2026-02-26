a=int(input("Enter number of rows: "))
b=a//2
for i in range(0,b+1):
    for j in range(0,b-i):
        print(" ",end="")
    for k in range(0,2*i+1):
        print("*",end="")
    print()
for i in range(b):
    for j in range(i+1):
        print(" ",end="")
    for k in range(2*(b-i)-1):
        print("*",end="")
    print()
