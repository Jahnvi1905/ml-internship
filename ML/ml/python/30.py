# wap to input range of numbers and print all even numbers in btw 
a = int(input(" Enter First Number : "))
b = int(input("Enter Last umber : "))
x=a
c=0
while x<b:
    x=x+1
    if  x%2!=0:
        print("odd",x)
        c=c+1
print("c",c)     
     
    
    