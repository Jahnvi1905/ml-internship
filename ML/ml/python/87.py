r=int(input("enter the number"))
y=int(input("enter the number"))
max=lambda r,y:r if r>y else y if y>r else y
print("max value",max(r,y))