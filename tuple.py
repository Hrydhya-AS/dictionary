mytuple=("apple","banana","orange","grapes","cherry",)
print(mytuple)

mytuple=(1,2,3,4,5)
print(mytuple[0])
print(mytuple[-1])
print(mytuple[len(mytuple)//2])

mytuple=(1,2,3,4)
print(len(mytuple))

mytuple=(1,2,3,4,2,6)
x=mytuple.count("2")
print(x)

mytuple=("apple","banana","orange","grapes","cherry",)
x=mytuple.index("orange")
print(x)

mytuple=("apple","banana","orange","grapes","cherry",)
if "banana" in mytuple:  #a=input("enter name:")
                          #if a in mytuple
    print("exist")
else:
    print("not exist")


mytuple=(1,20,4,55,7)
print(max(mytuple))
print(min(mytuple))
print(sum(mytuple))


a=("apple","banana","orange","grapes","cherry")
for i in range(len(a)):
    print(a[i])

mytuple=("apple","banana","orange","grapes")
print(mytuple[::-1])

mytuple=(1,2,80,50,45,5)
even=odd=0
for i in mytuple:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print("even",even)
print("odd",odd)

tuple=(1,2,3,5,6)
for i in range(len(tuple)):
    print(tuple[i])

"""
tuple=(1,2,3,4,6,7)
i=0
while i<len(tuple):
    print(tuple[i])
    i=i+1
    """

