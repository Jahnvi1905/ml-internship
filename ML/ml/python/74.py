# w.a.p to input a str and print word with odd len
x=input("enter the string for x:")
# a=len(x)
newstr = list(x.split(' '))
for i in newstr:
    if (len(i)%2!=0):
        print(i,"==>",len(i))