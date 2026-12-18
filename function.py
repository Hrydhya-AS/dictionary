def my_function():
    a=11
    b=22
    c=a+b
    return c
print("sum =",my_function())


#find cube of fxed numbers
def my_function():
    a=3
    b=3**3
    return b
print("cube of number:",my_function())


#add(num1,num2)that accept 2 num as parameter,calculate their sum,print result
def my_function(num1,num2):
    c=num1+num2
    return c
num1=int(input("enter the num1:"))
num2=int(input("enter te num2:"))
print("sum=",my_function(num1,num2))

#largest(a,b,c)accept 3 num as parametr and print largest
"""def largest(a,b,c):
    d=max(largest)
    return d
a=int(input("enter the num1:"))
b=int(input("enter te num2:"))
c=int(input("enter te num3:"))
high=max(largest)
print("largest=",high)"""

a=list(int(input("enter the list:")))
b={}
for i in a:
    if a.count(i)>1:
        print("duplicate:",i)
    elif(a.count(i)==1):
        print("unique:",i)
frequency=[]
for i in a:
    if i not in frequency:
        print(i,":",a.count(i))
        print.append(i)


list=[1,56,33,4]

    


dict={
    "a":10,
    "b":20
}
dict1={
    "b":30,
    "c":40
}
result=dict.copy()
for key in dict1:
    if key in result:
        result[key]+=dict1[key]
    else:
        result[key]=dict1[key]
print(result)

list=list(int(input("enter the list:")))
fre={}
for i in list:
    if i in fre:
        fre[i]+=1
    else:
        fre[i]=1
print(fre)








def greet(name):
    print("welcome",name)
name=input("enter your name:")
greet(name)


def largest(a,b):
    if a>b:
        return a
    else:
        return b
a=int(input("enter first num"))
b=int(input("enter the sec num"))
print("largest number:",largest(a,b))


def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
        return fact
    n=nt(input("entera number:"))
    print(factorial(n))


def is_prime(num):
    if num<2:
        return False
    for i in range(2,num):
        if num&i==0:
            return False
        return True
    num=int(input("enter a number:"))
print(is_prime(num)) 


def vowels(text):
    count=0
    for letter n text:
        if letter.lower() in "aeiou":
        count=count+1
    return count
text=input("enter string")
print("num of vowels:",vowels(text))


    