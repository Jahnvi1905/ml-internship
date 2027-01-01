# w.a.p to input enter markes of 3 sub and print pass or not and 
p=int(input("enter the markes"))
c=int(input("enter the markes"))
m=int(input("enter the markes"))
total=p+c+m
per=total*100/300
print("total",total)
print("per",per)
# if p>=40 and c>=40 and m>=40:
#     print("pass")
# else:
#     print("not pass")
if per<=100 and per>=90 :
    print("A")
elif per>=80 and per<=70:
    print("B")
elif per>=70 and per<=60:
    print("C")
elif per>=60 and per<=50:
    print("D")
else:
    print("E")