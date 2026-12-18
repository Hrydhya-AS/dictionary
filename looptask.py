#print the multiplication table of 5

for i in range(1,11):
    print("5*",i,"=",i*5)


num=int(input("enter the number:"))
n=num
for i in range(1,21):
    print(n,"*",i,"=",n*i)

#sum of all even numbers from 1 to n 

a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
sum=0
for i in range(a,b):
 if(i%2==0):
     sum=sum+1
print(sum)

