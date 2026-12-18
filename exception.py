"""try:
    a=int(input("enter the num:"))
    b=int(input("enter the num2:"))
    c=a/b
    print("a/b=%d"%c)
except:
    print("cant devided by zero")
    print("outside exception")


    
try:
    a=int(input("enter the num:"))
    b=int(input("enter the num2:"))
    c=a/b
    print("a/b=%d"%c)
except Exception as e:
    print("cant devided by zero")
    print(e)
else:
    print("hi am else bock")
    print("outside exception")
#devision calculator
#accept two num and perform devision.handle the exception usr enter 0 as denominator
try:
    a=int(input("enter num1:"))
    b=int(input("enter num2:"))
    c=a/b
    print("a/b=%d"%c)
except:
    print("cant devided by zero")
    print("outside exception")"""


#age valdation
#accept a person age if age is negative or greater than 120 raise value error with an appropriate  msg 
try:
    age=int(input("enter persons age:"))
    if age<=0 :
        raise ValueError("that is a negative num")
except Exception as e:
        print(e)
print("outside exception")

#student mark
#if user enter a non numeric value,handle the exception.marks are outside the range 0-100,raise a value error
try:
     mark=int(input("enter marks:"))
     if mark<=0 and mark>=100:
          raise ValueError("invalid marks")
except Exception as e:
     print(e)
     