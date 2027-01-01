# w.a.p 
a=input("enter any string : ")
print(a)
newstr = list(a.split(' '))
# for ch in reversed(a):
#     print(ch,end="@")
# for ch in(a):
#     print(ch,end="@")
for ch in newstr:
    print(ch,"==>",len(ch))