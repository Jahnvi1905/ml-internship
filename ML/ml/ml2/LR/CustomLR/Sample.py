import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
from sklearn.preprocessing import normalize

a=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
a=np.array(a)
# print(a)
# print(a.shape)
a=a.reshape(a.shape[0],1)
# print(a.shape)(15,1)
for i in range(0,a.shape[0]):
    # print(a[i],end="")
    print(i,end=" ")#0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
print("\n")

for i in range(0,a.shape[0],2):
    # print(a[i],end="")
    print(i,end=" ")#0 2 4 6 8 10 12 14
print("\n")

for i in range(0,a.shape[0],3):
    # print(a[i],end="")
    print(i,end=" ")#0 3 6 9 12
print("\n")

