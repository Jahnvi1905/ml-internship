# w.a.p to input elements in empty list until -1 is enter display find it's len without useing len function also ask user to enter to remove to list and prinrt
mylist=[]
x=int(input("enter the number"))
for i in range(x):
    i=int(input("enter the number"))
    if(i==-1):
     print("not allowed")
     break
    else:
       mylist.append(i)
print(mylist)
c=int(input("enter the number"))
mylist.remove(c)
print(mylist)