mylist=[1,2,3,4,5,6,7]
print(mylist[0])
print(mylist[1])
print(mylist[2])
print(mylist[3])
print(mylist[4])
print(mylist[5])
print(mylist[0:6])
print(mylist[:])
print(mylist[2:5])
print(mylist[1:6:2])


mylist=["john",145,"ram"]
print(mylist)

mylist=["apple","banana","orange"]
print(mylist[1])

mylist=["apple","banana","orange"]
print(mylist[1:3])

mylist=["apple","banana","orange"]
mylist[2]="cherry"
print(mylist)

mylist=["Smrithi","Rahul","paru"]
if "Rahul in mylist":
    print("rahul is in my list")

mylist=["apple","orange","banana"]
mylist.insert(2,"cherry")
print(mylist)

mylist=["apple","orange","banana"]
mylist.append("cherry")
print(mylist)

mylist=["apple","orange","banana"]
mylist2=["pineapple","blueberry","cherry"]
mylist.extend(mylist2)
print(mylist)

mylist=["apple","orange","banana"]
mylist.remove("apple")
print(mylist)

mylist=["apple","orange","banana"]
mylist.pop(2)
print(mylist)

mylist=["apple","orange","banana"]
del mylist

mylist=["apple","orange","banana"]
del mylist [1]
print(mylist)