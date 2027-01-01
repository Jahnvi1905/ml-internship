import numpy as np
a=np.array([10,20,-10,-50,45,57,67,89,34,-2,-3,-5])
# print(a)
b=a[a>0]
print(b)
c=a[a<0]
print(c)
d=a[a>20]
print(d)
e=a[a%2==0]
print(e)
o=a[a%2!=0]
print(o)