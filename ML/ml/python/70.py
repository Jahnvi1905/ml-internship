list=[]
cnt=0
c=0
a=0
print("enter -1 to exit :")
while(1):
    x=int(input("enter the number"))
    if (x==-1):
        print("loop is stoped")
        break
    else:
            list.append(x)
            cnt+=1
print(list)   
print(cnt)
c=int(input("enter the number"))
list.remove(c)
print(list)