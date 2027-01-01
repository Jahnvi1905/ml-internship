# w.a.p append is use for arr form
x=int(input("enter the number"))
mylist = []
for i in range(x):
    a=int(input("enter the number"))
    mylist.append(a)
flag = 0
print(mylist)
h=int(input("enter the number"))
for y in mylist:
    if (h==y):
        flag=1
        break
if flag==1:
    print("found",h)
else:
    print("no found",h)

