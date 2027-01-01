import numpy as np


#==========1D array=============
# myarr = np.array([10,12,14,11,5])
# # print(np.argmin(myarr))
# myindex = np.argmin(myarr)
# print(myindex)

###=========2D Array=====
myarr = np.array([[10,12,14],[8,6,4],[101,1,4]])
print(np.argmin(myarr, axis=1)) #======> [0,2,1]
print(np.argmin(myarr,axis=0)) #======> [1,2,1]
# myindex = np.argmin(myarr)
# print(myindex)
