import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
list=np.array([1,2,3,4,5,6])
# print(list.shape)
# print(list)
x=list[np.newaxis,:]
print(x,x.shape)#row vector
y=list[:,np.newaxis]
print(y,y.shape)#colum vector
