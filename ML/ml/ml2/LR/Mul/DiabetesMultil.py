import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from sklearn import datasets,linear_model
diabetes=datasets.load_diabetes()
diabetes_x=diabetes.data[:,:9]
print(diabetes_x.shape)
diabetes_y=diabetes.data[:,9:10]
print(diabetes_y.shape)
diabetes_x_train=diabetes_x[:-42]
print(diabetes_x_train.shape)##(400,9)
diabetes_x_test=diabetes_x[-42:]
print(diabetes_x_test.shape)##(42,9)
diabetes_y_train=diabetes_y[:-42]
print(diabetes_y_train.shape)##(400,1)
diabetes_y_test=diabetes_y[-42:]
print(diabetes_y_test.shape) #(42,1)
lr_model= linear_model.LinearRegression()
lr_model.fit(diabetes_x_train,diabetes_y_train)
pred_y_diabetes=lr_model.predict(diabetes_x_test)
print(pred_y_diabetes)
print(pred_y_diabetes.shape)
# plt.plot(diabetes_x_train,diabetes_y_train)
# plt.plot(diabetes_x_test,pred_y_diabetes)
# plt.plot(diabetes_x_test,diabetes_y_test)
# plt.show()
print("mean squared error",mean_squared_error(diabetes_y_test,pred_y_diabetes))