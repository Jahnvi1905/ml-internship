# w.a.p fonud in py
x=int(input("enter the number"))
mylist = []
for i in range(x):
    a=int(input("enter the number"))
    mylist.append(a)
print(mylist)
h=int(input("enter the number"))

if h in mylist:
    print("found",h)
else:
    print("no found",h)

