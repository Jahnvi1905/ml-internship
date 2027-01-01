# WAP to input three numbres and find greatest of three
a=int(input("enter number"))
b=int(input("enter number"))
c=int(input("enter number"))
if a>b and a>c:
    print("Max number is :",a)
elif b>c and b>a:
    print("Max number is :",b)
elif c>a and c>b:
    print("Max number is :",c)
else  :
    print("Number is equal !")