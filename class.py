n=int(input("number of electricity consumed="))
if n<=100:
    units=n*2
    print("total amount=",units)
elif n<=200:
     units=n*3
     print("total amount=",units)
elif n>=200:
    units=n*5
    print("total amount=",units)
else:
    print("invalid")


c_name=(input("enter the name:"))
amount=int(input("enter the total purchase amount:"))
c_type=(input("customer is?(regular or premium)"))
code=(input("couponcode?(save10 or save20 or none)"))
if(c_type=="premium"):
    if(amount>=10000):
        dis=20
        discount=amount*dis/100
        purchase=amount-discount
        print("20% discount and total amount=",purchase)
    elif(amount>=5000 and amount<=10000):
        dis=15
        discount=amount*dis/100
        purchase=amount-discount
        print("15% discount and total amount=",purchase)
    else:
        dis=10
        discount=amount*dis/100
        purchase=amount-discount
        print("10% DISCOUNT and total amount=",purchase)
else:
    if(amount>=10000):
        dis=10
        discount=amount*dis/100
        purchase=amount-discount
        print("10% discount and total amount=",purchase)
    elif(amount>=5000 and amount<=10000):
        dis=5
        discount=amount*dis/100
        purchase=amount-discount
        print("5% discount and total amount=",purchase)
    else:
        print("no discount")
    if(code=="save10"):
        if(amount>=2000):
            dis=10
            discount=purchase*dis/100
            total=purchase-discount
            print("10% additional discount and total=",total)
    elif code=="save20":
        if(amount>=5000):
            dis=20
            discount=purchase*dis/100
            total=purchase-discount
            print("10% additional discount and total=",total)
    else:
        print("no Discount")
            


     





