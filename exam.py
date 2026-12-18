"""num=(input("enter the number:"))
for i in range(1,num+1):
    print(i)
    for j in range(1,i+1):
        print(j)



mark=int(input("enter te marks(0-100):"))
if mark<0 or mark>100:
    print("invalid marks")
elif(mark>=90):
    print("a grade")
elif(mark>=80):
    print("b grade")
elif(mark>=70):
    print("c grade")
elif(mark>=60):
    print("d grade")
else:
    print("fail")



a=input("enter a string:")
count=0
for char in a():
    count=count+1
    print("total=",count)



c=str(input("enter a sentence"))


p=input("enter a string:")
if(p==p[::-1]):
 print("palindrome")
else:
 print("not a palindrome")


a=int(input("enter the 1st length"))
b=int(input("enter the second length"))
c=int(input("enter the third length"))
if a==b and a==c:
   print("equilateral triangle")
elif a==b and a!=c:
   print("isosceles triangle")
elif a!=b and a!=c:
   print("scalene triangle")
else:
   print("invalid")


time=int(input(""))"""

#removing the common element
var1=[5,4,1,3,2]
var2=[6,8,4,7,5]
a=(list((set(var1)|set(var2))-(set(var1)&set(var2))))
print(a)

count=0
for i in range(100,201):
    if i%3==0 and i%5==0:
        count=count+1
print(count)

var=(4,3,2,1,7,6,8,5,9)
a=max(var)
b=min(var)
print("max",a)
print("min",b)
print(a-b)


var=["yes","no","yes","yes","no","yes"]
