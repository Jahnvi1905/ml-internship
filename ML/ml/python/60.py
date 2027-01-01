# w.a.p to print all numbers div by M amd N in the list
mylist = [10,20,30,40,50]
M=int(input("enetr the number"))
N=int(input("enter the number"))
for x in mylist:
    if (x%M==0 and x%N==0):
     print(x,"div")
# else:
#      print("not div",x)