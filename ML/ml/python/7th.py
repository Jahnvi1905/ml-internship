# w.a.p to input marks of pcm and print the total and %
p=float(input("enter marks"))
c=float(input("enter marks"))
m=float(input("enter marks"))
total_marks=int(input("enter total marks"))
total=p+c+m
print("total",total)
per=(total*100)/total_marks
print("per",per)
# the physics=80,chem=80,math=80 and total= ,per=
print(f"physics={p} chem={c} math={m} total={total} per={per}")