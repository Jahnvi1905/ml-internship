# w.a.p list of 10 element and remove  even element from list
list=[102,20,4,54,7,8,5,3,26,5]
print(list)
# a=[]
for i in list[:]:
    # if (i%2!=0)
    if(i%2==0):
        list.remove(i)
        # a.append(i)
# list=a
print(list)
    
