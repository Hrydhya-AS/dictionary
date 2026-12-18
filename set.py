"""
set={"apple","banana","orange"}
print(set)
print(type(set))"""

#using set()
myset=set(["monday","tuesday","wednesday"])
print(myset)

myset=set(["monday","tuesday","wednesday"])
for x in myset:
    print(x)

myset={"ram","manu","maya"}
myset.add("akshay")
myset.add("ragav")
print(myset)

myset={"ram","manu","maya"}
myset.update(["akshay","amal","arav"])
print(myset)

myset={"ram","manu","maya"}
myset.discard("ram")
print(myset)
myset.remove("manu")
print(myset)


"""myset=("arav","hema")
myset.discard("lilly")
print(myset)
myset.remove("yash")
print(myset)"""

thisset={1,2,3}
thisset.clear()
print(thisset)

#union of two sets
name1={"yadhav","rishi","smrithi"}
name2={"paru","mallu"}
print(name1|name2)

#intersection operator
name1={"yadhav","rishi","smrithi"}
name2={"paru","mallu","rishi"}
print(name1&name2)

#difference
name1={"yadhav","rishi","smrithi"}
name2={"paru","mallu","rishi"}
print(name1-name2)

#symmetric difference  (except common)
name1={"yadhav","rishi","smrithi"}
name2={"paru","mallu","rishi","smrithi"}
print(name1^name2)

#set comparison
a={"a","h","n","b"}
b={"a","h"}
c={"a","b","c"}
print(a>b)  #subset
print(a<b)   #superset
print(a==c)  #equivalent

#task
fruit={"apple","banana","orange","cherry","strawberry"}
print(fruit)

colors={"green","red","yellow"}
colors2={"blue","black"}
print(colors|colors2)

num={1,2,3,4,5}
num.remove(3)
print(num)

lan={"java","python","c++"}
a=str(input("enter the language:"))
if a in lan:
    print("exist")
else:
    print("not exist")


city={"kochi","kozhikode","kollam"}
count=0
for x in city:
    count=count+1
print("total city=",count)

studenceinpython={"yogesh","peter","akshaya"}
studenceinjava={"milan","aravind","akshaya"}
print(studenceinpython|studenceinjava)
print(studenceinpython&studenceinjava)
print(studenceinpython-studenceinjava)
print(studenceinpython^studenceinjava)

#convert to set
marks=[45,56,45,78,90,56,89]
mark2=set(marks)
print(mark2)

a=int(input("enter 8 numbers seperated by space:"))
b=set(a)
print(b)


num={2,4,6,10,5,3}
for i in num:
    if i%2==0:
        print(i)


a={"arun","miya","lal"}
b={"arun","abhi"}
print(a&b)
print(a|b)

a={2,4}
b={2,4,6,8}
print(a>b)

