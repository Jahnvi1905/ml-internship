import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from sklearn import datasets,linear_model
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
df=pd.read_csv("data\\carprices.csv")
print(df.head())
print(df.shape)
# plt.scatter(df['Mileage'],df['Sell Price($)'])
# plt.xlabel("Mileage")
# plt.ylabel("Sell Price($)")
# plt.show()
# plt.scatter(df['Age(yrs)'],df['Sell Price($)'])
# plt.xlabel("age(yrs)")
# plt.ylabel("sell price($)")
# plt.show()

x=df[['Mileage','Age(yrs)']]
y=df[['Sell Price($)']]

 
x_train,x_test,y_train,y_tset=train_test_split(x,y,test_size=0.3)
print(x_test.shape)
print(x_train.shape)
print(y_train.shape)
print(y_tset.shape)
lr_model=linear_model.LinearRegression()
lr_model.fit(x_train,y_train)
y_pred=lr_model.predict(x_test)
print(y_pred.shape)
print("car price pred",y_pred)
# print("mean squared error",mean_squared_error(y_tset,y_pred))

