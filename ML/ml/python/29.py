# wap rev a number
a=int(input("enter the number"))
r=0
while a!=0:
    p=a%10
    r= r * 10 + p
    a=int(a/10)
print(r)