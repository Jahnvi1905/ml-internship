# w.a.p to cheak it's traingale is valid or not
a = int(input("enter angle"))
b = int(input("enter angle"))
c = int(input("enter angle"))
total=a+b+c
if total == 180 and a>0 and b>0 and c>0:
    print("valid")
else:
    print("not valid")
