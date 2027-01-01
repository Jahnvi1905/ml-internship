# wap to find gcd
a=int(input("enter the number"))
b=int(input("enter the number"))
while a != b:
    if a>b:
        a=a-b
        b=b-a
        print("gcd",a,b)
    elif b>a:
        b=b-a
        a=a-b
        print("gcd",a,b)
    else:
        print("not ")

