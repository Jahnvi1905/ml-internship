import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
 
df=pd.read_csv("data\canada_per_capita_income.csv")
print(df.head())
print(df.tail())
print("print shape",df.shape)
from sklearn import linear_model
lr_model= linear_model.LinearRegression()
x=df[["year"]]
y=df["per_capita_income"]
lr_model.fit(x,y)
year=int(input("\n enter year "))
result = lr_model.predict([[year]])
print("Prediction value is ",result,"for year :",year)
plt.scatter(df.year,df.per_capita_income,color="blue")
plt.xlabel("year")
plt.ylabel("per_capita_income")
plt.show()