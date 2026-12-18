dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
print(dict)


#print capital of a given country
dict={
    "India":"NewDelhi",
    "France":"Paris",
    "Germany":"Berlin",
    "China":"Beijing",
    "Brazil":"Brasilia"
    }
x=dict["Germany"]
print(x)


#print price
dict={
    "name":"watch",
    "price":3000,
    "stock":1
}
x=dict["price"]
print(x)


#add a new keyvalue pair email
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
x=dict.keys()
print(x)
dict["email"]="hry123@gmail.com"
print(x)


#update the value of an existing key in a dict
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
dict.update({"age":21})
print(dict)

#remove a specific key using pop
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
dict.pop("age")
print(dict)

#remove last inserted keyvalue pair using popitem
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
dict.popitem()
print(dict)

#delete a key using del
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
del dict["age"]
print(dict)

# check it exist in a dict
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
if "age" in dict:
    print("exist")
else:
    print("not exist")

#find total
dict={
    "sname":"hrydhya",
    "age":20,
    "course":"dataanalytics"
}
print(len(dict))


#print only the studence who scored above average mark
students={
    "maya":45,
    "dev":88,
    "ishan":30
}
keys=list(students)
average=sum(students.values())/3
print(average)
for x,y in students.items():
   if y>average:
      print(x,y) 

#create 2 dic..merge them..product appears in both dic keep higher price
dict={
    "watch":2500,
    "phone":60000
}
dict1={
    "clock":3000,
    "phone":45000
}
for item in dict1:
    if item not in dict:
        dict[item]=dict1[item]
    elif dict1[item]>dict[item]:
          dict[item]=dict1[item]
print(dict)

#count the frequency of each word in a sentence and print the word with the highest frequency
count=0
sen=str(input("enter the sentence:"))
for i in range(len(sen)):
    count=count +1
print (sen)

#increase the salary by 15% for employee earning < 30000
dict={
    "hridhi":80000,
    "jeffin":20000,
    "jovin":65000
}
for name in dict:
    if dict[name]<30000:
        a=dict[name]*1.15
print(a)

#nested dictionary ..print student who scored highest marks
dict={
    "student1":{
    "name":"hrydhya",
    "age":20,
    "marks":88
},
    "student2":{
    "name":"ram",
    "age":21,
    "marks":66
},
    "student3":{
    "name":"isha",
    "age":23,
    "marks":34
},
}



a={
    "bottle":3,
    "soap":6
}
for i,j in a.items():
    if j<5:
        print(i)