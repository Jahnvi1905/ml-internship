## Data science ~ pre processing
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("data\homeprices.csv")

print(df)

## MACHINE LEARNING
from sklearn import linear_model

print("Home Prediction Model, for Single Area Prediction")
lr_model= linear_model.LinearRegression()
x=df[["area"]]
# print("Shape of Features : ",x.shape)
y=df["price"]
# print("Shape of Labels :",y.shape)
##Training model
lr_model.fit(x,y)
# result = lr_model.predict([[3300]])
##testing model

df_test=pd.read_csv("DATA\\areas.csv")
#print(df_test)
pred_price=lr_model.predict(df_test)
#print(pred_price)
df_test["pred_priced"]=pred_price
print(df_test)
df_test.to_csv("data/predicted_prices.csv", index=False)
df_pred=pd.read_csv("data/predicted_prices.csv")
plt.xlabel("area (sq.feet)",fontsize=20)
plt.ylabel("price(rs.)",fontsize=20)
plt.title("plotting Traning Data")
plt.scatter(df.area,df.price,color='red',marker='+')
plt.plot(df.area,df.price,color='red',marker='+')
plt.show()
plt.xlabel("area (sq.feet)",fontsize=20)
plt.ylabel("price(rs.)",fontsize=20)
plt.title("plotting predicted Data")
plt.scatter(df_pred.area,df_pred.pred_priced,color='red',marker='+')
plt.plot(df_pred.area,df_pred.pred_priced,color='red',marker='+')
plt.show()