import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_squared_error
from sklearn import datasets,linear_model
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
df=pd.read_csv("Data\\diabetes.csv")
print(df.shape)
# print(df.head())
# print(df.keys())
# i=1
# for column in df:
#     print(i,".",column)
#     i+=1
x=df.drop("Outcome",axis=1)
# print(x.shape)
y=df[["Outcome"]]
# print(y.shape)
# scaleing the data
x= x - x.min() / (x.max() - x.min())
# print(x[:5]) 
scaler=MinMaxScaler()
x=scaler.fit_transform(x)
#print(x[:3])
# spliting the data
x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.25)
print(x_train.shape)
print(x_test.shape)
print(y_train.shape)
print(y_test.shape)

# training the data
lr_model= linear_model.LinearRegression()
lr_model.fit(x_train,y_train)
pred_y_diabetes=lr_model.predict(x_test)
print(pred_y_diabetes[:5])
print(pred_y_diabetes.shape)

pred=lr_model.predict([[6,148,72,35,0,33.6,0.627,50]])
print(pred)

Preganancies = input("Enter Preganancies: ")
Preganancies = int(Preganancies)
Glucose = input("Enter Glucose: ")
Glucose = int(Glucose)
BloodPressure = input("Enter BloodPressure: ")
BloodPressure = int(BloodPressure)
SkinThickness = input("Enter SkinThickness: ")
SkinThickness = int(SkinThickness)
Insulin = input("Enter Insulin: ")
Insulin = int(Insulin)
BMI = input("Enter BMI: ")
BMI = float(BMI)
DiabetesPedigreeFunction = input("Enter DiabetesPedigreeFunction: ")
DiabetesPedigreeFunction = float(DiabetesPedigreeFunction)
Age = input("Enter Age: ")
Age = int(Age)
pred = lr_model.predict([[Preganancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
print("Prediction for the given input: ", pred)