import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn import datasets,linear_model
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LogisticRegression
import warnings
warnings.filterwarnings("ignore")
df=pd.read_csv("data/insurance_data.csv")
# print(df.head())
# print(df.shape)
# plt.scatter(df.age,df.bought_insurance,marker='+',color='r')
# plt.show()
X=df[['age']]
y=df[['bought_insurance']]
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.1,random_state=42)
model=LogisticRegression()
model.fit(X_train,y_train)
# age=int(input("enter the age"))
# y_pred=model.predict([[age]])
# y_pred=model.predict_proba([[age]])
# print("Predict",y_pred)
print(X_test)
print(model.predict(X_test))
print(model.predict_proba(X_test))
# print("Training data size:", X_train.shape)(24,1)
# print("Testing data size:", X_test.shape)(3,1)
# print("Training data size:", y_train.shape)(24,1)
# print("Testing data size:", y_test.shape)(3,1)
