#inverted triangle
 
#a=int(input("enter the limit:"))
#for i in range(a,0,-1):
#    print("*" * i)

 
#a=int(input("enter the limit:"))
#for i in range(0,a,1):
#    print("*" * i)

n=int(input("enter the number:"))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()

    

