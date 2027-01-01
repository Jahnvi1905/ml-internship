# wap to take two list and find non macthing element from list
s1=[10,20,30,40,50]
s2=[20,40,60,70,90]
print("list ",end="\n")
print("list 1 : ",s1)
print("list 2 :",s2)
print("list ",end="\n")
print("list 1 : ",set(s1))
print("list 2 :",set(s2))
# set difference operation on set..
print("s1-s2")
print(list(set(s1)-set(s2)))
print("s2-s1")
print(list(set(s2)-set(s1)))