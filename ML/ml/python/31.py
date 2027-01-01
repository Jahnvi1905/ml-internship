# wap to cheack whether triangle is equilateral , scalene or isosceles
a=int(input("enter the number"))
b=int(input("enter the number"))
c=int(input("enter the number"))
if a==b==c:
         print("triangle is equil")
elif a==b or b==c or a==c:
        print("triangle is  scalene")
else:
        print("triangle is isosceles")

   
