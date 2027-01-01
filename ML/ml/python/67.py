# create a list from specified start to end index and transfer that data to anoter list
list=[10,20,30,40,50,60,70,80,90,100]
# print(list)
a=int(input("enter the number"))
b=int(input("enter the number"))
if(a>=0 and b<=len(list)):
    list1=list[a:b]
    print("list1",list1)
else:
    print("not list")