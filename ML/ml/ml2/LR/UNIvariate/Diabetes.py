import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from sklearn import datasets,linear_model
diabetes=datasets.load_diabetes()
# print(diabetes.DESCR)
# print(diabetes.keys())
# print(diabetes.data) Features
# print(diabetes.target) label
# print(diabetes.data.shape)(442,10)
# print(diabetes.data[0]) last Record
# print(diabetes.data[441]) last Record
# x=diabetes.data[:3]
# print(x) 
# print(x.shape)
diabetes_x=diabetes.data[:,np.newaxis,0]
# print(diabetes_x.shape)#(442,1,10)
# print(diabetes_x[:10])
diabetes_x_train=diabetes_x[:-30]
# print(diabetes_x_train.shape)
diabetes_x_test=diabetes_x[-30:]
# print(diabetes_x_test.shape)

diabetes_y=diabetes.data[:,np.newaxis,9]
diabetes_y_train=diabetes_y[:-30]
# print(diabetes_y_train.shape)
diabetes_y_test=diabetes_y[-30:]
# print(diabetes_y_test.shape)
lr_model= linear_model.LinearRegression()
lr_model.fit(diabetes_x_train,diabetes_y_train)
pred_y_diabetes=lr_model.predict(diabetes_x_test)
print(pred_y_diabetes)
print(pred_y_diabetes.shape)
plt.scatter(diabetes_x_train,diabetes_y_train)
plt.plot(diabetes_x_test,pred_y_diabetes)
plt.plot(diabetes_x_test,diabetes_y_test)
plt.show()
print("mean squared error",mean_squared_error(diabetes_y_test,pred_y_diabetes))