square=lambda x:x**2
print(square(6))

cube=lambda x:x**3
print(cube(3))

evenodd=lambda x:"even" if x % 2==0 else "odd"
print(evenodd(5))

greater=lambda a,b:a if a>b else b 
print(greater(10,30))

"""smaller=lambda a,b:a if a<b else b 
print(smaller(10,30))

absolute=lambda x: x if x>=0 else -x 
print(absolute(-10))

rec=lambda length,width:
length*width
print(rec(4,8))

"""

#displa position num along with each element in list
name=["isha","rahul","maya"]
for index,values in enumerate(name,start=1):
    print(index,values)

#compine two list (studentname,mark)into a single colection of pairs
name=["smrithi","adhi","neelima"]
marks=[30,45,49]
for name,mark in zip(name,marks):
    print(f"{name} scored {mark}")

#seperate a collection of paired value  into two individual 
zipped=[("regha",56),("aswin",55)]
name,scores=zip(*zipped)
print(name)
print(scores)

#convert all num in a list into their squares
a=[2,3,5]
def double(val):
    return val*2
b=list(map(double,a))
print(b)

#display only even num 

def even(x):
    return x%2==0
a=[3,4,6,5]
evennum=filter(even,a)
print(evennum)


#arrange num in ascending order
mystr=(2,4,5,66)
sorted1=sorted(mystr)
print(sorted1)

#list element in revere order
a=["asif","yadu","irfan"]
print(items[::-1])

#a="yadu"
#print(list(reversed(string)))


#roll num starting from 101
name=["isha","rahul","maya"]
for index,values in enumerate(name,start=100):
    print(index,values)

#compine employee name and salary
name=["smrithi","adhi","neelima"]
salary=[30000,4500,49000]
for name,salary in zip(name,sal):
    print(f"{name} scored {sal}")

#seperate product name and prices
product=[("lap",60000)("phone"=75000)]
name,prices=zip(*product)
print(list(names))
print(prices)