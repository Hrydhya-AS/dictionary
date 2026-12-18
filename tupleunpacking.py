mytuple=("apple","banana","orange")
(green,yellow,red)=mytuple
print(green)
print(yellow)
print(red)

mytuple=("apple","banana","orange","kiwi","cherry","strawberry")
(green,yellow,*red)=mytuple
print(green)
print(yellow)
print(red)

mytuple=("apple","banana","orange","kiwi","cherry","strawberry")
(green,*yellow,red)=mytuple
print(green)
print(yellow)
print(red)
