#mystr=input("enter the string:")
#count=0
#for i in mystr:
#    if i in ("aeiou"):
#        count=count+1
#print(count)

#a=input("enter list of words:").split(",")
#b=[]
#for word in a:
#    if word[0] in "aeiouAEIOU":
#        b.append(word)
#print(b)


num=int(input("enter the num:"))
if num>1:
    for i in range(2,num):
        if (num%i==0):
            print("False")
            break
    else:
        print("True")


a=[4,67,88,9]
largest=max(a)
smallest=min(a)
print(largest)
print(smallest)


mystr=input("enter a string:")
if mystr==mystr[::-1]:
    print("True")
else:
    print("False")

list=[10,20,30,40,50]
sum=0
avr=0
for i in list:
    sum=sum+i
    avr=sum/len(list)
print("sum=",sum)
print("average of the list is:",avr)

mystr=input("enter the string:")
print("the rev order is",mystr[::-1])

