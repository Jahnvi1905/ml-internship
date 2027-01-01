# map function
# in py  map function is used when we want to apply same function repeatedly on different set of element
def squ(y):
    return y*y
num=[2,3,4,6,7,9]
# for i in num:
#     print(squ(i))  
r=map(squ,num)
# print(r)
print(list(r))
# note : 1 map is beeter option of loop
# 2 map is faster thean loop 
# 3 map return result as list