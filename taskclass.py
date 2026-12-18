#
#strr=str(input("enter the string:"))
#if len(strr)>=3:
#    if strr.endswith("ing"):
#        strr=strr+"ly"
#        print(strr)
#    else:
#        strr=strr+"ing"
#        print(strr)
#else:
#    print(strr)

#armstrong or not 22=2^2+2^2=22

#num=int(input("enter the number"))
#num1=str(num)
#a=num
#sum=0
#count=len(num1)
#while num>0:
#    d=num%10
#   sum=sum+(d**count)
#    num=num//10
#if sum==a:
#    print("number is armstrong")
# else:
#    print("not an armstrong number")


#strong number or not
#num=int(input("enter the number"))
#a=num
#sum=0
#while a>0:
#    digit=a%10
#    fact=1
#    for i in range(1,digit+1):
#        fact=fact*i
#    sum=sum+fact
#    a=a//10
#    if sum==num:
#        print("strong number")
#    else:
#        print("not a strong number")

#list
num=[45,12,89,23,67]
num.sort()
print(num)
num.sort(reverse=True)
print(num)
num.append("100")
print(num)
num.insert(2,"50")
print(num)
num.remove(23)
print(num)
print(num.pop())
print(num.index(89))
num.count(12)
print(num)
num.reverse()
print(num)
num1=num.copy()
print(num1)
list=[1,2,3,4]
num.extend(list)
print(num)
num[1]=999
print(num)
print(len(num))
if 67 in num:
    print("yes")
num.clear()
print(num)


#string

#string=str(input("enter the string:"))
#rev=""
#for i in string:
#    rev=i+rev
#print("reverse:",rev)


#string=str(input("enter the string:"))
#rev=""
#for i in string:
#    rev=i+rev
#if string==rev:
#    print("palimdrome")
#else:
#    print ("not palindrome")


#string=str(input("enter the string:"))
#char=input("enter the character:")
#o=string.count(char)
#print(o)

#string=str(input("enter the string:"))
#a=""
#for i in string:
#    if i in "aeiouAEIOU":
#        a=a+"*"
#    else:
#        a=a+i
#print(a)   


#string=str(input("enter the string:"))
#for i in range(len(string)):
#    if i%2==0:
#        print(string(i))
# 
"""string=str(input("enter the string:"))
for i in range(len(string)):
    if i%2!=0:
        print(string(i))
    

string=str(input("enter the string:"))
result=""
for  i in string:
    if i !=" ":
        result=result+i
print(result)


string=str(input("enter the string:"))
a=string.split()
print(len(a))

string=input("enter the string:")
a=string.split()
for a in a:
    print(a)

    
string=str(input("enter the string:"))
a=string.split()
i=""
for a in  a:
    if len(a)>len(a):
     print(i)"""

"""numbers=[12,5,18,7,25,30,9,42]
new=[]
for x in numbers:
    x=x*x
    new.append(x)
print(new)

names=["Alice","Bob","charlie","David","Eva"]
new=[]
for x in names:
    new.append(x.upper())
    print(new)

    names=["Alice","Bob","charlie","David","Eva"]
new=[]
for x in names:
    new.append(x.lower())
    print(new)


    names=["Alice","Bob","charlie","David","Eva"]
new=[]
for x in names:
    new.append(x.len())
    print(new)"""



"""new=[]
count=5
for n in range(0,count+1):
    n=input("enter the list:")
    if n%2==0:
     new.append(n)
    print(new)"""

"""n=int(input("enter the number:"))
for i in range(1,n+1):
    for j in range(i):
        print(i,end="")
    print()

n=int(input("enter the number:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end="")
    print()"""


#count the num of spaces in string  find wheater a string contain only alphabets
s=("i like apple")
count=0
for i in s:
    if i.isspace():
        count=count+1
print(count)


s=("hello")
a=s.isalpha()
print(a)

#create a menu driven calculator to perform addition mul div sub
#remove duplicate character from a strng
#create a list of integer replace every negative number with 0

a=int(input("enter the 1st numbers:"))
b=int(input("enter the 2nd number:"))
choice=int(input("enter your choice"))
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")
if choice==1:
   print(a+b)
elif choice==2:
   print(a-b)
elif choice==3:
   print(a*b)
elif choice==4:
    print(a/b)
else:
    print("invalid")


mystr=("apple","banana","apple","orange")
result=""
for char in mystr:
    if char not in result:
        result+=char
print(result)


wage=float(input("enter the hourly wage:"))
hours=float(input("number of hours they worked in a week:"))
if hours<=40:
    grosspay=wage*hours
else:
    overtime=hours-40
    grosspay=(40*wage)+(overtime*wage*1.5)
print("grosspay",grosspay)

 

number=[10,22,-3,5,-56]
for i in range(len(number)):
    if number[i]<0:
        number [i]=0
print(number)